package net.beastsmp.entity;

import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.Goal;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.phys.Vec3;

import java.util.EnumSet;
import java.util.List;

/**
 * Signature moves, Mowzie-style: every move has a readable wind-up (the animation starts, nothing hurts yet),
 * the hit at a fixed tick, then a recovery while the animation finishes (the punish window).
 */
public final class BeastMoves {
	/** called every tick of the move: t = ticks since start */
	public interface Step { void tick(WildBeast self, ServerLevel level, LivingEntity target, int t, Move move); }

	public record Move(String anim, double minRange, double maxRange, int cooldown, int length, float chance, Step step) {}

	private BeastMoves() {}

	// ------------------------------------------------------------------ helpers
	static float dmg(WildBeast self, double mult) { return (float) (self.getAttributeValue(Attributes.ATTACK_DAMAGE) * mult); }

	static void sound(WildBeast self, ServerLevel level, SoundEvent s, float vol, float pitch) {
		level.playSound(null, self.getX(), self.getY(), self.getZ(), s, SoundSource.HOSTILE, vol, pitch);
	}

	static List<Player> players(WildBeast self, double r) {
		return self.level().getEntitiesOfClass(Player.class, self.getBoundingBox().inflate(r),
				p -> p.isAlive() && !p.isCreative() && !p.isSpectator() && p.distanceTo(self) <= r);
	}

	/** hit every player in a frontal arc */
	static void arc(WildBeast self, ServerLevel level, double reach, double halfAngleDeg, float damage, double knock, double lift) {
		Vec3 look = Vec3.directionFromRotation(0, self.getYRot());
		double cos = Math.cos(Math.toRadians(halfAngleDeg));
		for (Player p : players(self, reach + self.getBbWidth() / 2)) {
			Vec3 to = p.position().subtract(self.position()).multiply(1, 0, 1);
			if (to.lengthSqr() > 1e-4 && to.normalize().dot(look) < cos) continue;
			if (p.hurtServer(level, self.damageSources().mobAttack(self), damage) && knock > 0) {
				Vec3 push = to.lengthSqr() > 1e-4 ? to.normalize().scale(knock) : look.scale(knock);
				p.push(push.x, lift, push.z);
				p.syncVelocity = true;
			}
		}
	}

	static void leap(WildBeast self, LivingEntity target, double speed, double up) {
		Vec3 d = target.position().subtract(self.position()).multiply(1, 0, 1);
		if (d.lengthSqr() < 1e-4) return;
		d = d.normalize().scale(speed);
		self.setDeltaMovement(d.x, up, d.z);
		self.syncVelocity = true;
	}

	// ------------------------------------------------------------------ big cats
	static final Move POUNCE = new Move("pounce", 4.0, 10.0, 100, 22, 0.5f, (self, level, target, t, m) -> {
		if (t == 1) sound(self, level, SoundEvents.HOGLIN_ANGRY, 1.2f, 0.6f);
		if (t == 8) { leap(self, target, 1.25, 0.45); sound(self, level, SoundEvents.HOGLIN_ATTACK, 1.2f, 0.6f); }
		if (t > 8 && !self.moveHit && self.distanceTo(target) < 2.6 + self.getBbWidth() / 2) {
			self.moveHit = true;
			if (target.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, 1.35)))
				target.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 40, 1), self);
		}
	});
	static final Move SWIPE = new Move("swipe", 0.0, 3.8, 50, 16, 0.6f, (self, level, target, t, m) -> {
		if (t == 7) {
			arc(self, level, 3.8, 60, dmg(self, 1.1), 0.9, 0.25);
			level.sendParticles(ParticleTypes.SWEEP_ATTACK, self.getX() + Vec3.directionFromRotation(0, self.getYRot()).x * 1.8, self.getY() + 1.2,
					self.getZ() + Vec3.directionFromRotation(0, self.getYRot()).z * 1.8, 1, 0, 0, 0, 0);
			sound(self, level, SoundEvents.PLAYER_ATTACK_SWEEP, 1.0f, 0.7f);
		}
	});
	static final Move ROAR = new Move("roar", 0.0, 18.0, 400, 32, 0.25f, (self, level, target, t, m) -> {
		if (t == 8) {
			sound(self, level, SoundEvents.RAVAGER_ROAR, 2.2f, 0.75f);
			level.sendParticles(ParticleTypes.SONIC_BOOM, self.getX(), self.getY() + 1.6, self.getZ(), 1, 0, 0, 0, 0);
			for (Player p : players(self, 10)) p.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 60, 0), self);
			// the pride answers: nearby lions and lionesses join in, faster and stronger
			for (WildBeast ally : level.getEntitiesOfClass(WildBeast.class, self.getBoundingBox().inflate(24),
					b -> b != self && (b.kind() == WildBeast.Kind.LION || b.kind() == WildBeast.Kind.LIONESS))) {
				ally.setTarget(target);
				ally.addEffect(new MobEffectInstance(MobEffects.SPEED, 200, 0));
				ally.addEffect(new MobEffectInstance(MobEffects.STRENGTH, 200, 0));
			}
			self.addEffect(new MobEffectInstance(MobEffects.STRENGTH, 200, 0));
		}
	});

	// ------------------------------------------------------------------ kraken
	static final Move GRAB = new Move("grab", 2.0, 11.0, 110, 28, 0.6f, (self, level, target, t, m) -> {
		if (t == 1) sound(self, level, SoundEvents.SQUID_AMBIENT, 2.0f, 0.4f);
		if (t == 10 && self.hasLineOfSight(target)) {
			Vec3 pull = self.position().add(0, 1.0, 0).subtract(target.position());
			Vec3 v = pull.normalize().scale(Math.min(1.6, 0.25 * pull.length()));
			target.setDeltaMovement(v.x, v.y - 0.25, v.z);
			target.syncVelocity = true;
			target.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, 0.6));
			target.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 80, 2), self);
			target.addEffect(new MobEffectInstance(MobEffects.MINING_FATIGUE, 80, 1), self);
			sound(self, level, SoundEvents.SQUID_SQUIRT, 1.6f, 0.5f);
		}
	});
	static final Move SLAM = new Move("slam", 0.0, 7.0, 80, 26, 0.5f, (self, level, target, t, m) -> {
		if (t == 15) {
			for (Player p : players(self, 7.5)) {
				if (!p.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, 1.15))) continue;
				Vec3 away = p.position().subtract(self.position()).multiply(1, 0, 1);
				away = away.lengthSqr() > 1e-4 ? away.normalize().scale(1.3) : Vec3.ZERO;
				p.push(away.x, 0.7, away.z); p.syncVelocity = true;
			}
			level.sendParticles(ParticleTypes.SPLASH, self.getX(), self.getY() + 1, self.getZ(), 140, 3, 1, 3, 0.4);
			level.sendParticles(ParticleTypes.BUBBLE, self.getX(), self.getY() + 1, self.getZ(), 80, 3, 1, 3, 0.3);
			sound(self, level, SoundEvents.GENERIC_EXPLODE.value(), 1.2f, 0.5f);
		}
	});
	static final Move INK = new Move("ink", 0.0, 12.0, 300, 18, 0.35f, (self, level, target, t, m) -> {
		if (t == 6) {
			level.sendParticles(ParticleTypes.SQUID_INK, self.getX(), self.getY() + 1.5, self.getZ(), 400, 4, 2.5, 4, 0.05);
			for (Player p : players(self, 12)) {
				p.addEffect(new MobEffectInstance(MobEffects.BLINDNESS, 120, 0), self);
				p.addEffect(new MobEffectInstance(MobEffects.DARKNESS, 160, 0), self);
			}
			self.addEffect(new MobEffectInstance(MobEffects.SPEED, 80, 1));
			sound(self, level, SoundEvents.SQUID_SQUIRT, 2.0f, 0.4f);
		}
	});
	static final Move WHIRL = new Move("whirl", 0.0, 16.0, 420, 80, 0.3f, (self, level, target, t, m) -> {
		if (t < 10) return;
		for (Player p : players(self, 16)) {
			Vec3 to = self.position().subtract(p.position());
			Vec3 tang = new Vec3(-to.z, 0, to.x).normalize().scale(0.06);
			Vec3 v = to.normalize().scale(0.07).add(tang);
			p.push(v.x, -0.03, v.z); p.syncVelocity = true;
			if (t % 20 == 0) p.hurtServer(level, self.damageSources().drown(), 4.0f);
		}
		if (t % 4 == 0) level.sendParticles(ParticleTypes.BUBBLE_COLUMN_UP, self.getX(), self.getY(), self.getZ(), 60, 6, 2, 6, 0.2);
		if (t % 20 == 10) sound(self, level, SoundEvents.BUBBLE_COLUMN_WHIRLPOOL_AMBIENT, 2.0f, 0.6f);
	});


	// ------------------------------------------------------------------ charge helper: run straight along the direction locked at 'start'
	static void charge(WildBeast self, ServerLevel level, LivingEntity target, int t, int start, int stop, double speed, double mult, double knock, double lift) {
		if (t == start) {
			Vec3 d = target.position().subtract(self.position()).multiply(1, 0, 1);
			self.moveDir = d.lengthSqr() > 1e-4 ? d.normalize() : Vec3.directionFromRotation(0, self.getYRot());
			sound(self, level, SoundEvents.RAVAGER_ROAR, 1.6f, 1.2f);
		}
		if (t < start || t > stop || self.moveHit) return;
		Vec3 v = self.moveDir.scale(speed);
		self.setDeltaMovement(v.x, self.getDeltaMovement().y, v.z);
		self.setYRot((float) (Math.toDegrees(Math.atan2(-self.moveDir.x, self.moveDir.z))));
		if (t % 3 == 0) level.sendParticles(ParticleTypes.CAMPFIRE_COSY_SMOKE, self.getX(), self.getY() + 0.2, self.getZ(), 3, 0.5, 0.1, 0.5, 0.01);
		for (Player p : players(self, 1.6 + self.getBbWidth() / 2)) {
			self.moveHit = true;
			if (p.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, mult))) {
				p.push(self.moveDir.x * knock, lift, self.moveDir.z * knock); p.syncVelocity = true;
			}
			sound(self, level, SoundEvents.ANVIL_LAND, 0.8f, 0.6f);
		}
	}
	/** keep the target pinned in front of the jaws (death roll / maul) */
	static void hold(WildBeast self, LivingEntity target, double reach) {
		Vec3 mouth = self.position().add(Vec3.directionFromRotation(0, self.getYRot()).scale(reach + self.getBbWidth() / 2)).add(0, 0.2, 0);
		Vec3 pull = mouth.subtract(target.position());
		target.setDeltaMovement(pull.x * 0.6, Math.min(0.1, pull.y * 0.5), pull.z * 0.6);
		target.syncVelocity = true;
	}

	// ------------------------------------------------------------------ the rest of the wild
	static final Move MAUL = new Move("bite", 0.0, 3.2, 70, 24, 0.5f, (self, level, target, t, m) -> {
		if (t == 4 && self.distanceTo(target) < 3.2 + self.getBbWidth() / 2) self.moveHit = true;
		if (self.moveHit && t >= 4 && t <= 20) {
			hold(self, target, 1.2);
			if (t % 6 == 4) { target.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, 0.55)); sound(self, level, SoundEvents.HOGLIN_ATTACK, 1f, 0.7f); }
		}
	});
	static final Move POUNCE_BIG = new Move("pounce", 4.0, 12.0, 90, 22, 0.6f, (self, level, target, t, m) -> {
		if (t == 8) { leap(self, target, 1.45, 0.5); sound(self, level, SoundEvents.HOGLIN_ATTACK, 1.3f, 0.5f); }
		if (t > 8 && !self.moveHit && self.distanceTo(target) < 2.6 + self.getBbWidth() / 2) {
			self.moveHit = true;
			if (target.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, 1.6)))
				target.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 50, 2), self);
		}
	});
	static final Move CHOMP = new Move("chomp", 0.0, 4.2, 60, 20, 0.6f, (self, level, target, t, m) -> {
		if (t == 3) sound(self, level, SoundEvents.RAVAGER_AMBIENT, 1.5f, 0.6f);
		if (t == 11) { arc(self, level, 4.2, 45, dmg(self, 1.7), 0.6, 0.2); sound(self, level, SoundEvents.RAVAGER_ATTACK, 1.5f, 0.6f); }
	});
	static final Move HIPPO_CHARGE = new Move("charge", 5.0, 14.0, 160, 32, 0.5f, (self, level, target, t, m) ->
			charge(self, level, target, t, 6, 30, 0.6, 1.3, 1.8, 0.5));
	static final Move RHINO_CHARGE = new Move("scrape", 6.0, 20.0, 140, 56, 0.6f, (self, level, target, t, m) -> {
		if (t % 5 == 1 && t < 20) level.sendParticles(ParticleTypes.CAMPFIRE_COSY_SMOKE, self.getX(), self.getY() + 0.1, self.getZ(), 4, 0.6, 0.05, 0.6, 0.01);
		if (t == 20) self.triggerAnim("moves", "charge");
		charge(self, level, target, t, 20, 54, 0.75, 1.7, 2.4, 0.7);
	});
	static final Move GORE = new Move("gore", 0.0, 3.6, 70, 16, 0.6f, (self, level, target, t, m) -> {
		if (t == 8) arc(self, level, 3.6, 40, dmg(self, 1.2), 0.5, 1.0);
	});
	static final Move BEAR_SLAM = new Move("slam", 0.0, 4.5, 110, 28, 0.5f, (self, level, target, t, m) -> {
		if (t == 4) sound(self, level, SoundEvents.POLAR_BEAR_WARNING, 1.8f, 0.6f);
		if (t == 19) {
			for (Player p : players(self, 4.8)) if (p.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, 1.5))) { p.push(0, 0.7, 0); p.syncVelocity = true; }
			level.sendParticles(ParticleTypes.EXPLOSION, self.getX(), self.getY() + 0.2, self.getZ(), 3, 1.5, 0.1, 1.5, 0);
			sound(self, level, SoundEvents.GENERIC_EXPLODE.value(), 0.8f, 0.7f);
		}
	});
	static final Move BEAR_SWIPE = new Move("swipe", 0.0, 3.8, 50, 20, 0.6f, (self, level, target, t, m) -> {
		if (t == 6 || t == 11) { arc(self, level, 3.8, 60, dmg(self, 0.8), 0.7, 0.2); sound(self, level, SoundEvents.PLAYER_ATTACK_SWEEP, 1f, 0.6f); }
	});
	static final Move BEAR_ROAR = new Move("roar", 0.0, 14.0, 360, 32, 0.3f, (self, level, target, t, m) -> {
		if (t == 6) {
			sound(self, level, SoundEvents.POLAR_BEAR_WARNING, 2.4f, 0.5f);
			for (Player p : players(self, 10)) p.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 100, 0), self);
			self.addEffect(new MobEffectInstance(MobEffects.STRENGTH, 160, 0)); self.addEffect(new MobEffectInstance(MobEffects.RESISTANCE, 160, 0));
		}
	});
	static final Move CHEST_BEAT = new Move("beat", 0.0, 14.0, 300, 34, 0.35f, (self, level, target, t, m) -> {
		if (t >= 6 && t <= 28 && t % 4 == 2) sound(self, level, SoundEvents.NOTE_BLOCK_BASEDRUM.value(), 2.0f, 0.55f);
		if (t == 28) { self.addEffect(new MobEffectInstance(MobEffects.STRENGTH, 200, 1)); self.addEffect(new MobEffectInstance(MobEffects.RESISTANCE, 200, 0));
			for (Player p : players(self, 10)) p.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 60, 0), self); }
	});
	static final Move POUND = new Move("pound", 0.0, 5.0, 90, 24, 0.5f, (self, level, target, t, m) -> {
		if (t == 13) {
			for (Player p : players(self, 5.2)) if (p.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, 1.3))) {
				Vec3 a = p.position().subtract(self.position()).multiply(1, 0, 1); a = a.lengthSqr() > 1e-4 ? a.normalize() : Vec3.ZERO;
				p.push(a.x * 0.8, 0.8, a.z * 0.8); p.syncVelocity = true; }
			level.sendParticles(ParticleTypes.EXPLOSION, self.getX(), self.getY() + 0.2, self.getZ(), 4, 2, 0.1, 2, 0);
			sound(self, level, SoundEvents.GENERIC_EXPLODE.value(), 0.9f, 0.6f);
		}
	});
	static final Move THROW = new Move("throw", 0.0, 3.2, 120, 22, 0.5f, (self, level, target, t, m) -> {
		if (t == 6 && self.distanceTo(target) < 3.2 + self.getBbWidth() / 2) self.moveHit = true;
		if (self.moveHit && t > 6 && t < 12) hold(self, target, 0.8);
		if (self.moveHit && t == 12) {
			target.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, 1.0));
			Vec3 l = Vec3.directionFromRotation(0, self.getYRot() + 40);
			target.setDeltaMovement(l.x * 2.0, 0.9, l.z * 2.0); target.syncVelocity = true;
			sound(self, level, SoundEvents.RAVAGER_ROAR, 1.2f, 1.4f);
		}
	});
	static final Move STRIKE = new Move("strike", 1.5, 6.0, 40, 12, 0.7f, (self, level, target, t, m) -> {
		if (t == 4) { leap(self, target, 0.9, 0.15); sound(self, level, SoundEvents.SILVERFISH_AMBIENT, 1.2f, 0.5f); }
		if (t > 4 && !self.moveHit && self.distanceTo(target) < 1.8 + self.getBbWidth() / 2) {
			self.moveHit = true;
			if (target.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, 1.3))) target.addEffect(new MobEffectInstance(MobEffects.POISON, 160, 1), self);
		}
	});
	static final Move SPIT = new Move("spit", 3.0, 9.0, 140, 18, 0.5f, (self, level, target, t, m) -> {
		if (t == 9) {
			Vec3 from = self.getEyePosition(); Vec3 dir = target.getEyePosition().subtract(from).normalize();
			for (int k = 1; k < 18; k++) { Vec3 q = from.add(dir.scale(k * 0.5)); level.sendParticles(ParticleTypes.ITEM_SLIME, q.x, q.y, q.z, 2, 0.05, 0.05, 0.05, 0); }
			for (Player p : players(self, 9.5)) {
				Vec3 to = p.getEyePosition().subtract(from);
				if (to.normalize().dot(dir) < 0.93) continue;
				p.addEffect(new MobEffectInstance(MobEffects.BLINDNESS, 70, 0), self);
				p.addEffect(new MobEffectInstance(MobEffects.POISON, 100, 1), self);
				p.hurtServer(level, self.damageSources().mobAttack(self), 2.0f);
			}
			sound(self, level, SoundEvents.LLAMA_SPIT, 1.2f, 0.7f);
		}
	});
	static final Move PINCH = new Move("pinch", 0.0, 3.6, 50, 16, 0.6f, (self, level, target, t, m) -> {
		if (t == 6) {
			arc(self, level, 3.6, 50, dmg(self, 1.0), 0.0, 0.0);
			if (self.distanceTo(target) < 3.6 + self.getBbWidth() / 2) target.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 50, 3), self);
			sound(self, level, SoundEvents.SPIDER_HURT, 1f, 0.5f);
		}
	});
	static final Move STING = new Move("sting", 0.0, 4.6, 80, 18, 0.5f, (self, level, target, t, m) -> {
		if (t == 10 && self.distanceTo(target) < 4.6 + self.getBbWidth() / 2 && target.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, 1.25))) {
			target.addEffect(new MobEffectInstance(MobEffects.POISON, 120, 1), self);
			target.addEffect(new MobEffectInstance(MobEffects.WITHER, 60, 0), self);
			sound(self, level, SoundEvents.BEE_STING, 1.2f, 0.5f);
		}
	});
	static final Move CROC_LUNGE = new Move("lunge", 1.5, 7.0, 50, 14, 0.7f, (self, level, target, t, m) -> {
		if (t == 4) { leap(self, target, 1.1, 0.2); sound(self, level, SoundEvents.TURTLE_AMBIENT_LAND, 1.4f, 0.5f); }
		if (t > 4 && !self.moveHit && self.distanceTo(target) < 2.0 + self.getBbWidth() / 2) {
			self.moveHit = true; target.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, 1.4));
		}
	});
	static final Move DEATH_ROLL = new Move("roll", 0.0, 2.6, 160, 42, 0.5f, (self, level, target, t, m) -> {
		if (t == 2 && self.distanceTo(target) < 2.6 + self.getBbWidth() / 2) { self.moveHit = true; sound(self, level, SoundEvents.GENERIC_SPLASH, 1.5f, 0.6f); }
		if (!self.moveHit || t < 2 || t > 40) return;
		hold(self, target, 0.9);
		target.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 10, 4), self);
		if (t % 10 == 0) { target.hurtServer(level, self.damageSources().mobAttack(self), dmg(self, 0.55));
			level.sendParticles(ParticleTypes.SPLASH, self.getX(), self.getY() + 0.6, self.getZ(), 30, 0.8, 0.3, 0.8, 0.2); }
	});

	public static List<Move> movesFor(WildBeast.Kind k) {
		return switch (k) {
			case LION -> List.of(POUNCE, SWIPE, ROAR);
			case LIONESS -> List.of(POUNCE, SWIPE, MAUL);
			case TIGER -> List.of(POUNCE_BIG, SWIPE, MAUL);
			case HIPPO -> List.of(CHOMP, HIPPO_CHARGE);
			case RHINO -> List.of(RHINO_CHARGE, GORE);
			case GRIZZLY -> List.of(BEAR_SLAM, BEAR_SWIPE, BEAR_ROAR);
			case GORILLA -> List.of(CHEST_BEAT, POUND, THROW);
			case COBRA -> List.of(STRIKE, SPIT);
			case SCORPION -> List.of(PINCH, STING);
			case CROCODILE -> List.of(CROC_LUNGE, DEATH_ROLL);
			case KRAKEN -> List.of(GRAB, SLAM, INK, WHIRL);
			default -> List.of();
		};
	}

	/** animations a move switches to mid-way (registered as triggerable too) */
	public static List<String> extraAnims(WildBeast.Kind k) {
		return k == WildBeast.Kind.RHINO ? List.of("charge") : List.of();
	}

	/** runs one move at a time; higher priority than plain melee so moves interrupt the chase */
	public static final class MovesGoal extends Goal {
		private final WildBeast self;
		private final List<Move> moves;
		private final int[] cooldowns;
		private Move current;
		private int t;

		public MovesGoal(WildBeast self) {
			this.self = self;
			this.moves = movesFor(self.kind());
			this.cooldowns = new int[this.moves.size()];
			this.setFlags(EnumSet.of(Flag.MOVE, Flag.LOOK));
		}

		private void cool() { for (int i = 0; i < this.cooldowns.length; i++) if (this.cooldowns[i] > 0) this.cooldowns[i]--; }

		@Override
		public boolean canUse() {
			cool();
			LivingEntity target = this.self.getTarget();
			if (this.moves.isEmpty() || target == null || !target.isAlive() || this.self.tickCount % 5 != 0) return false;
			if (this.self.kind().water == 1 && !this.self.isInWater()) return false;
			double d = this.self.distanceTo(target) - this.self.getBbWidth() / 2;
			boolean rage = this.self.getHealth() < this.self.getMaxHealth() * 0.5f;
			for (int i = 0; i < this.moves.size(); i++) {
				Move m = this.moves.get(i);
				if (this.cooldowns[i] > 0 || d < m.minRange() || d > m.maxRange()) continue;
				if (this.self.getRandom().nextFloat() > m.chance() * (rage ? 1.5f : 1f)) continue;
				this.current = m;
				this.cooldowns[i] = rage ? m.cooldown() / 2 : m.cooldown();
				return true;
			}
			return false;
		}

		@Override public boolean canContinueToUse() { return this.current != null && this.t < this.current.length() && this.self.isAlive(); }
		@Override public boolean requiresUpdateEveryTick() { return true; }

		@Override
		public void start() {
			this.t = 0;
			this.self.moveHit = false;
			this.self.getNavigation().stop();
			this.self.triggerAnim("moves", this.current.anim());
		}

		@Override
		public void tick() {
			this.t++;
			cool();
			LivingEntity target = this.self.getTarget();
			if (target == null || !(this.self.level() instanceof ServerLevel level)) { this.t = 999; return; }
			this.self.getLookControl().setLookAt(target, 30f, 30f);
			if (this.t < 8) this.self.setYRot(this.self.yBodyRot);
			this.current.step().tick(this.self, level, target, this.t, this.current);
		}

		@Override public void stop() { this.current = null; }
	}
}
