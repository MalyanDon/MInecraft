package net.beastsmp.entity;

import net.minecraft.core.particles.ParticleOptions;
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

import java.util.ArrayList;
import java.util.EnumSet;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * Attack patterns v4 (Mowzie's / Cataclysm style).
 * <ul>
 *   <li>every move: readable wind-up -> hit on a fixed tick -> recovery (the punish window)</li>
 *   <li>combos: a move can chain into a follow-up (on hit, on miss, or always) - pounce -> pin, lunge -> death roll ...</li>
 *   <li>spacing: cats, sharks and the kraken circle their prey between attacks; cobras back off after striking</li>
 *   <li>telegraphs: ground rings / bubbles show where a slam or eruption will land - jump or step out</li>
 *   <li>shockwaves travel outward along the ground; jumping over the wave dodges it</li>
 *   <li>rage below half health: faster moves and extra rage-only moves</li>
 * </ul>
 */
public final class BeastMoves {
	public interface Step { void tick(WildBeast self, ServerLevel level, LivingEntity target, int t, Move move); }
	public interface Cond { boolean test(WildBeast self, LivingEntity target); }

	public enum Spacing { NONE, CIRCLE, RETREAT }

	/** chain conditions */
	static final int ALWAYS = 0, ON_HIT = 1, ON_MISS = 2;

	public static final class Move {
		final String id, anim;
		final double minRange, maxRange;
		final int cooldown, length;
		final float weight;
		final Step step;
		String next; float nextChance; int nextWhen;
		boolean rageOnly; int water; Cond cond;

		Move(String id, String anim, double minRange, double maxRange, int cooldown, int length, float weight, Step step) {
			this.id = id; this.anim = anim; this.minRange = minRange; this.maxRange = maxRange;
			this.cooldown = cooldown; this.length = length; this.weight = weight; this.step = step;
		}
		Move then(String id, float chance, int when) { this.next = id; this.nextChance = chance; this.nextWhen = when; return this; }
		Move rage() { this.rageOnly = true; return this; }
		/** same move, but only unlocked in rage (for kinds that get it late) */
		Move rageCopy() {
			Move c = new Move(this.id, this.anim, this.minRange, this.maxRange, this.cooldown, this.length, this.weight, this.step);
			c.next = this.next; c.nextChance = this.nextChance; c.nextWhen = this.nextWhen; c.water = this.water; c.cond = this.cond; c.rageOnly = true;
			return c;
		}
		/** 1 = only while in water, 2 = only on land */
		Move water(int w) { this.water = w; return this; }
		Move when(Cond c) { this.cond = c; return this; }
		public String anim() { return this.anim; }
		public String id() { return this.id; }
	}

	static Move mv(String id, String anim, double min, double max, int cd, int len, float w, Step s) { return new Move(id, anim, min, max, cd, len, w, s); }
	static Move mv(String anim, double min, double max, int cd, int len, float w, Step s) { return new Move(anim, anim, min, max, cd, len, w, s); }

	private BeastMoves() {}

	// ================================================================== helpers
	static float dmg(WildBeast self, double mult) { return (float) (self.getAttributeValue(Attributes.ATTACK_DAMAGE) * mult); }

	static void sound(WildBeast self, ServerLevel level, SoundEvent s, float vol, float pitch) {
		level.playSound(null, self.getX(), self.getY(), self.getZ(), s, SoundSource.HOSTILE, vol, pitch);
	}

	static List<Player> players(WildBeast self, double r) {
		return self.level().getEntitiesOfClass(Player.class, self.getBoundingBox().inflate(r),
				p -> p.isAlive() && !p.isCreative() && !p.isSpectator() && p.distanceTo(self) <= r);
	}

	static List<Player> playersAt(WildBeast self, Vec3 c, double r) {
		return self.level().getEntitiesOfClass(Player.class, new net.minecraft.world.phys.AABB(c, c).inflate(r, 3, r),
				p -> p.isAlive() && !p.isCreative() && !p.isSpectator() && p.position().distanceTo(c) <= r);
	}

	static Vec3 look(WildBeast self) { return Vec3.directionFromRotation(0, self.getYRot()); }

	static Vec3 flat(Vec3 v) { v = v.multiply(1, 0, 1); return v.lengthSqr() > 1e-4 ? v.normalize() : Vec3.ZERO; }

	static boolean hurt(WildBeast self, ServerLevel level, LivingEntity e, float amount) {
		return e.hurtServer(level, self.damageSources().mobAttack(self), amount);
	}

	static void knock(LivingEntity e, Vec3 dir, double h, double up) {
		e.push(dir.x * h, up, dir.z * h);
		e.syncVelocity = true;
	}

	/** hit every player in a frontal arc (each player once per move) */
	static void arc(WildBeast self, ServerLevel level, double reach, double halfAngleDeg, float damage, double kb, double lift) {
		Vec3 lk = look(self);
		double cos = Math.cos(Math.toRadians(halfAngleDeg));
		for (Player p : players(self, reach + self.getBbWidth() / 2)) {
			Vec3 to = p.position().subtract(self.position()).multiply(1, 0, 1);
			if (to.lengthSqr() > 1e-4 && to.normalize().dot(lk) < cos) continue;
			if (hurt(self, level, p, damage) && (kb > 0 || lift > 0)) knock(p, to.lengthSqr() > 1e-4 ? to.normalize() : lk, kb, lift);
		}
	}

	static void leap(WildBeast self, LivingEntity target, double speed, double up) {
		Vec3 d = flat(target.position().subtract(self.position()));
		if (d == Vec3.ZERO) return;
		self.setDeltaMovement(d.x * speed, up, d.z * speed);
		self.syncVelocity = true;
	}

	/** leap that lands on the target: speed scales with distance */
	static void leapTo(WildBeast self, LivingEntity target, double up) {
		Vec3 d = target.position().subtract(self.position()).multiply(1, 0, 1);
		double dist = d.length();
		if (dist < 0.1) return;
		double sp = Math.min(2.2, dist / 13.0 + 0.25);
		Vec3 v = d.normalize().scale(sp);
		self.setDeltaMovement(v.x, up, v.z);
		self.syncVelocity = true;
	}

	/** circle of particles on the ground (telegraph) */
	static void ring(ServerLevel level, Vec3 c, double r, ParticleOptions p, int n) {
		for (int i = 0; i < n; i++) {
			double a = 2 * Math.PI * i / n;
			level.sendParticles(p, c.x + Math.cos(a) * r, c.y + 0.1, c.z + Math.sin(a) * r, 1, 0, 0.02, 0, 0);
		}
	}

	/** an expanding ground shockwave: call every tick from t0; jump over it to dodge (unless 'swimming' waves) */
	static void shockwave(WildBeast self, ServerLevel level, int t, int t0, int ticks, double r0, double r1, float damage, double kb, double up, boolean needsGround) {
		if (t < t0 || t >= t0 + ticks) return;
		double r = r0 + (r1 - r0) * (t - t0 + 1) / ticks;
		Vec3 c = self.position();
		ring(level, c, r, ParticleTypes.CLOUD, (int) Math.max(12, r * 7));
		ring(level, c, r, ParticleTypes.CRIT, (int) Math.max(8, r * 4));
		for (Player p : players(self, r + 1.2)) {
			double d = p.position().distanceTo(c);
			if (Math.abs(d - r) > 1.1 || self.hitIds.contains(p.getId())) continue;
			if (needsGround && !p.onGround()) continue;
			self.hitIds.add(p.getId());
			if (hurt(self, level, p, damage)) knock(p, flat(p.position().subtract(c)), kb, up);
		}
	}

	/** run straight along the direction locked at 'start'; optionally keeps going through players (trample) */
	static void charge(WildBeast self, ServerLevel level, LivingEntity target, int t, int start, int stop, double speed, double mult, double kb, double lift, boolean through) {
		if (t == start) {
			Vec3 d = flat(target.position().subtract(self.position()));
			self.moveDir = d != Vec3.ZERO ? d : look(self);
			sound(self, level, SoundEvents.RAVAGER_ROAR, 1.6f, 1.2f);
		}
		if (t < start || t > stop || (self.moveHit && !through)) return;
		Vec3 v = self.moveDir.scale(speed);
		self.setDeltaMovement(v.x, self.getDeltaMovement().y, v.z);
		self.setYRot((float) Math.toDegrees(Math.atan2(-self.moveDir.x, self.moveDir.z)));
		if (t % 3 == 0) level.sendParticles(ParticleTypes.CAMPFIRE_COSY_SMOKE, self.getX(), self.getY() + 0.2, self.getZ(), 3, 0.5, 0.1, 0.5, 0.01);
		if (t % 4 == 0 && through) {
			level.sendParticles(ParticleTypes.EXPLOSION, self.getX(), self.getY() + 0.1, self.getZ(), 1, 0.4, 0, 0.4, 0);
			sound(self, level, SoundEvents.RAVAGER_STEP, 1.4f, 0.6f);
		}
		for (Player p : players(self, 1.6 + self.getBbWidth() / 2)) {
			if (self.hitIds.contains(p.getId())) continue;
			self.hitIds.add(p.getId());
			self.moveHit = true;
			if (hurt(self, level, p, dmg(self, mult))) knock(p, self.moveDir, kb, lift);
			sound(self, level, SoundEvents.ANVIL_LAND, 0.8f, 0.6f);
		}
	}

	/** keep the target pinned in front of the jaws / in the arms */
	static void hold(WildBeast self, LivingEntity target, double reach) {
		Vec3 mouth = self.position().add(look(self).scale(reach + self.getBbWidth() / 2)).add(0, 0.2, 0);
		Vec3 pull = mouth.subtract(target.position());
		target.setDeltaMovement(pull.x * 0.6, Math.min(0.1, pull.y * 0.5), pull.z * 0.6);
		target.syncVelocity = true;
	}

	static boolean near(WildBeast self, LivingEntity target, double r) { return self.distanceTo(target) < r + self.getBbWidth() / 2; }

	/** a jump/lunge that bites whatever it reaches first */
	static void lungeHit(WildBeast self, ServerLevel level, LivingEntity target, int t, int from, double reach, double mult, MobEffectInstance fx) {
		if (t > from && !self.moveHit && near(self, target, reach)) {
			self.moveHit = true;
			if (hurt(self, level, target, dmg(self, mult)) && fx != null) target.addEffect(fx, self);
		}
	}

	// ================================================================== BIG CATS
	static final Move POUNCE = mv("pounce", 4.0, 10.0, 100, 22, 1.0f, (self, level, target, t, m) -> {
		if (t == 1) sound(self, level, SoundEvents.HOGLIN_ANGRY, 1.2f, 0.6f);
		if (t == 8) { leap(self, target, 1.25, 0.45); sound(self, level, SoundEvents.HOGLIN_ATTACK, 1.2f, 0.6f); }
		lungeHit(self, level, target, t, 8, 2.6, 1.35, new MobEffectInstance(MobEffects.SLOWNESS, 40, 1));
	}).then("pin", 0.85f, ON_HIT);
	static final Move POUNCE_BIG = mv("pounce_big", "pounce", 4.0, 12.0, 90, 22, 1.0f, (self, level, target, t, m) -> {
		if (t == 8) { leap(self, target, 1.45, 0.5); sound(self, level, SoundEvents.HOGLIN_ATTACK, 1.3f, 0.5f); }
		lungeHit(self, level, target, t, 8, 2.6, 1.6, new MobEffectInstance(MobEffects.SLOWNESS, 50, 2));
	}).then("pin", 0.7f, ON_HIT);
	/** pinned under the paws: three bites, can't run */
	static final Move PIN = mv("pin", 0.0, 99, 0, 40, 0f, (self, level, target, t, m) -> {
		if (t > 34 || !near(self, target, 3.4)) return;
		hold(self, target, 0.9);
		target.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 10, 4), self);
		if (t == 10 || t == 20 || t == 30) {
			hurt(self, level, target, dmg(self, 0.6));
			sound(self, level, SoundEvents.HOGLIN_ATTACK, 1.1f, 0.6f + t * 0.005f);
			level.sendParticles(ParticleTypes.DAMAGE_INDICATOR, target.getX(), target.getY() + 0.8, target.getZ(), 4, 0.3, 0.2, 0.3, 0.1);
		}
	});
	static final Move SWIPE = mv("swipe", 0.0, 3.8, 50, 16, 1.2f, (self, level, target, t, m) -> {
		if (t == 7) {
			arc(self, level, 3.8, 60, dmg(self, 1.1), 0.9, 0.25);
			Vec3 l = look(self);
			level.sendParticles(ParticleTypes.SWEEP_ATTACK, self.getX() + l.x * 1.8, self.getY() + 1.2, self.getZ() + l.z * 1.8, 1, 0, 0, 0, 0);
			sound(self, level, SoundEvents.PLAYER_ATTACK_SWEEP, 1.0f, 0.7f);
		}
	}).then("bite", 0.5f, ALWAYS);
	static final Move BITE = mv("bite", 0.0, 3.4, 30, 12, 0.6f, (self, level, target, t, m) -> {
		if (t == 6) { arc(self, level, 3.4, 40, dmg(self, 1.0), 0.3, 0.1); sound(self, level, SoundEvents.HOGLIN_ATTACK, 1f, 0.8f); }
	});
	/** three slashes while driving forward (tigers, and enraged lions) */
	static final Move RAKE = mv("rake", 0.0, 4.2, 90, 26, 1.0f, (self, level, target, t, m) -> {
		if (t == 4 || t == 11 || t == 18) {
			self.hitIds.clear();
			Vec3 l = look(self);
			self.setDeltaMovement(l.x * 0.35, self.getDeltaMovement().y, l.z * 0.35);
			arc(self, level, 4.0, 65, dmg(self, 0.75), 0.4, 0.15);
			level.sendParticles(ParticleTypes.SWEEP_ATTACK, self.getX() + l.x * 1.8, self.getY() + 1.2, self.getZ() + l.z * 1.8, 1, 0, 0, 0, 0);
			sound(self, level, SoundEvents.PLAYER_ATTACK_SWEEP, 1.0f, 0.6f + t * 0.02f);
		}
	});
	static final Move ROAR = mv("roar", 0.0, 18.0, 400, 32, 0.5f, (self, level, target, t, m) -> {
		if (t == 8) {
			sound(self, level, SoundEvents.RAVAGER_ROAR, 2.2f, 0.75f);
			level.sendParticles(ParticleTypes.SONIC_BOOM, self.getX(), self.getY() + 1.6, self.getZ(), 1, 0, 0, 0, 0);
			for (Player p : players(self, 10)) p.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 60, 0), self);
			for (WildBeast ally : level.getEntitiesOfClass(WildBeast.class, self.getBoundingBox().inflate(24),
					b -> b != self && (b.kind() == WildBeast.Kind.LION || b.kind() == WildBeast.Kind.LIONESS))) {
				ally.setTarget(target);
				ally.addEffect(new MobEffectInstance(MobEffects.SPEED, 200, 0));
				ally.addEffect(new MobEffectInstance(MobEffects.STRENGTH, 200, 0));
			}
			self.addEffect(new MobEffectInstance(MobEffects.STRENGTH, 200, 0));
		}
	});
	/** tiger's paralysing roar: everyone close freezes for a moment */
	static final Move TIGER_ROAR = mv("tiger_roar", "roar", 0.0, 9.0, 360, 32, 0.8f, (self, level, target, t, m) -> {
		if (t == 8) {
			sound(self, level, SoundEvents.RAVAGER_ROAR, 2.4f, 0.6f);
			level.sendParticles(ParticleTypes.SONIC_BOOM, self.getX(), self.getY() + 1.4, self.getZ(), 1, 0, 0, 0, 0);
			for (Player p : players(self, 9)) {
				p.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 45, 4), self);
				p.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 100, 0), self);
			}
		}
	}).then("rake", 0.7f, ALWAYS).rage();
	/** belly-low stalk, then a huge leap from far away */
	static final Move AMBUSH = mv("ambush", 7.0, 16.0, 200, 34, 1.4f, (self, level, target, t, m) -> {
		if (t < 18) {
			self.getNavigation().stop();
			self.setDeltaMovement(self.getDeltaMovement().multiply(0, 1, 0));
			if (t % 6 == 0) level.sendParticles(ParticleTypes.SMOKE, self.getX(), self.getY() + 0.1, self.getZ(), 2, 0.4, 0, 0.4, 0);
		}
		if (t == 19) { leapTo(self, target, 0.6); sound(self, level, SoundEvents.HOGLIN_ATTACK, 1.5f, 0.5f); }
		lungeHit(self, level, target, t, 19, 2.8, 2.0, new MobEffectInstance(MobEffects.SLOWNESS, 60, 2));
	}).then("pin", 0.7f, ON_HIT);
	/** lioness: quick bite to the legs */
	static final Move HAMSTRING = mv("hamstring", 0.0, 3.4, 45, 12, 1.4f, (self, level, target, t, m) -> {
		if (t == 6 && near(self, target, 3.4) && hurt(self, level, target, dmg(self, 0.8))) {
			target.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 70, 2), self);
			sound(self, level, SoundEvents.HOGLIN_ATTACK, 1f, 1.1f);
		}
	});

	// ================================================================== KRAKEN
	static final Move GRAB = mv("grab", 2.0, 11.0, 110, 28, 1.2f, (self, level, target, t, m) -> {
		if (t == 1) sound(self, level, SoundEvents.SQUID_AMBIENT, 2.0f, 0.4f);
		if (t == 10 && self.hasLineOfSight(target)) {
			Vec3 pull = self.position().add(0, 1.0, 0).subtract(target.position());
			Vec3 v = pull.normalize().scale(Math.min(1.6, 0.25 * pull.length()));
			target.setDeltaMovement(v.x, v.y - 0.25, v.z);
			target.syncVelocity = true;
			self.moveHit = true;
			hurt(self, level, target, dmg(self, 0.6));
			target.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 80, 2), self);
			target.addEffect(new MobEffectInstance(MobEffects.MINING_FATIGUE, 80, 1), self);
			sound(self, level, SoundEvents.SQUID_SQUIRT, 1.6f, 0.5f);
		}
	}).then("drag", 0.7f, ON_HIT);
	/** dragged down into the deep */
	static final Move DRAG = mv("drag", 0.0, 99, 0, 28, 0f, (self, level, target, t, m) -> {
		if (!near(self, target, 6)) return;
		hold(self, target, 1.4);
		target.setDeltaMovement(target.getDeltaMovement().add(0, -0.35, 0));
		self.setDeltaMovement(self.getDeltaMovement().add(0, -0.05, 0));
		if (t % 8 == 4) { target.hurtServer(level, self.damageSources().drown(), dmg(self, 0.3));
			level.sendParticles(ParticleTypes.BUBBLE, target.getX(), target.getY() + 1, target.getZ(), 30, 0.4, 0.6, 0.4, 0.1); }
	});
	static final Move SLAM = mv("slam", 0.0, 7.0, 80, 26, 1.0f, (self, level, target, t, m) -> {
		if (t >= 4 && t < 15 && t % 3 == 0) ring(level, self.position(), 7.0, ParticleTypes.BUBBLE, 40);
		shockwave(self, level, t, 15, 8, 1.5, 8.0, dmg(self, 1.15), 1.4, 0.7, false);
		if (t == 15) {
			level.sendParticles(ParticleTypes.SPLASH, self.getX(), self.getY() + 1, self.getZ(), 140, 3, 1, 3, 0.4);
			sound(self, level, SoundEvents.GENERIC_EXPLODE.value(), 1.2f, 0.5f);
		}
	});
	static final Move INK = mv("ink", 0.0, 12.0, 300, 18, 0.6f, (self, level, target, t, m) -> {
		if (t == 6) {
			level.sendParticles(ParticleTypes.SQUID_INK, self.getX(), self.getY() + 1.5, self.getZ(), 400, 4, 2.5, 4, 0.05);
			for (Player p : players(self, 12)) {
				p.addEffect(new MobEffectInstance(MobEffects.BLINDNESS, 120, 0), self);
				p.addEffect(new MobEffectInstance(MobEffects.DARKNESS, 160, 0), self);
			}
			self.addEffect(new MobEffectInstance(MobEffects.SPEED, 80, 1));
			sound(self, level, SoundEvents.SQUID_SQUIRT, 2.0f, 0.4f);
		}
	}).then("grab", 0.6f, ALWAYS);
	static final Move WHIRL = mv("whirl", 0.0, 16.0, 420, 80, 0.6f, (self, level, target, t, m) -> {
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
	}).then("slam", 0.8f, ALWAYS);
	/** tentacles burst up under every player nearby - bubbles mark the spot first, two waves */
	static final Move ERUPT = mv("erupt", 0.0, 24.0, 220, 50, 1.0f, (self, level, target, t, m) -> {
		if (t == 6 || t == 28) {
			self.marks.clear();
			for (Player p : players(self, 24)) self.marks.add(p.position());
			sound(self, level, SoundEvents.BUBBLE_COLUMN_WHIRLPOOL_AMBIENT, 2.0f, 0.5f);
		}
		boolean warn = (t > 6 && t < 20) || (t > 28 && t < 42);
		if (warn && t % 2 == 0) for (Vec3 c : self.marks) {
			ring(level, c, 1.4, ParticleTypes.BUBBLE, 10);
			level.sendParticles(ParticleTypes.BUBBLE_COLUMN_UP, c.x, c.y, c.z, 4, 0.5, 0.1, 0.5, 0.05);
		}
		if (t == 20 || t == 42) {
			for (Vec3 c : self.marks) {
				level.sendParticles(ParticleTypes.SPLASH, c.x, c.y + 0.5, c.z, 60, 0.6, 1.4, 0.6, 0.3);
				level.sendParticles(ParticleTypes.BUBBLE_COLUMN_UP, c.x, c.y, c.z, 40, 0.4, 1.5, 0.4, 0.4);
				for (Player p : playersAt(self, c, 1.7)) if (hurt(self, level, p, dmg(self, 0.95))) knock(p, Vec3.ZERO, 0, 1.1);
			}
			sound(self, level, SoundEvents.GENERIC_SPLASH, 2.0f, 0.5f);
		}
	});
	/** rage: a tidal wave rolls out in every direction */
	static final Move WAVE = mv("wave", 0.0, 16.0, 260, 32, 1.0f, (self, level, target, t, m) -> {
		if (t < 14 && t % 3 == 0) level.sendParticles(ParticleTypes.BUBBLE, self.getX(), self.getY() + 1, self.getZ(), 40, 2, 1.5, 2, 0.1);
		shockwave(self, level, t, 16, 14, 2.0, 16.0, dmg(self, 0.8), 2.2, 0.6, false);
		if (t >= 16 && t < 30) {
			double r = 2.0 + 14.0 * (t - 15) / 14.0;
			ring(level, self.position().add(0, 0.8, 0), r, ParticleTypes.SPLASH, (int) (r * 6));
		}
		if (t == 16) sound(self, level, SoundEvents.GENERIC_SPLASH, 2.5f, 0.4f);
	}).rage();

	// ================================================================== HIPPO / RHINO
	static final Move CHOMP = mv("chomp", 0.0, 4.2, 60, 20, 1.2f, (self, level, target, t, m) -> {
		if (t == 3) sound(self, level, SoundEvents.RAVAGER_AMBIENT, 1.5f, 0.6f);
		if (t == 11) { arc(self, level, 4.2, 45, dmg(self, 1.7), 0.6, 0.2); sound(self, level, SoundEvents.RAVAGER_ATTACK, 1.5f, 0.6f); }
	}).then("chomp2", 0.45f, ALWAYS);
	static final Move CHOMP2 = mv("chomp2", "chomp", 0.0, 99, 0, 20, 0f, (self, level, target, t, m) -> {
		if (t == 9) { arc(self, level, 4.4, 50, dmg(self, 1.4), 1.2, 0.3); sound(self, level, SoundEvents.RAVAGER_ATTACK, 1.5f, 0.5f); }
	});
	static final Move HIPPO_CHARGE = mv("charge", 5.0, 14.0, 160, 32, 1.0f, (self, level, target, t, m) ->
			charge(self, level, target, t, 6, 30, 0.6, 1.3, 1.8, 0.5, false)).then("chomp", 0.6f, ON_HIT);
	/** the threat yawn: a roaring snap that blasts everything in front away */
	static final Move GAPE = mv("gape", 0.0, 7.0, 180, 30, 0.8f, (self, level, target, t, m) -> {
		if (t == 4) sound(self, level, SoundEvents.RAVAGER_ROAR, 1.8f, 0.5f);
		if (t == 22) {
			arc(self, level, 7.0, 55, dmg(self, 0.7), 2.4, 0.6);
			for (Player p : players(self, 7)) p.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 100, 0), self);
			Vec3 l = look(self);
			level.sendParticles(ParticleTypes.SONIC_BOOM, self.getX() + l.x * 2.5, self.getY() + 1.2, self.getZ() + l.z * 2.5, 1, 0, 0, 0, 0);
			sound(self, level, SoundEvents.RAVAGER_ATTACK, 2.0f, 0.4f);
		}
	});
	/** rage: stampede straight through everything, stomping */
	static final Move TRAMPLE = mv("trample", 3.0, 16.0, 240, 40, 1.0f, (self, level, target, t, m) ->
			charge(self, level, target, t, 4, 38, 0.55, 1.0, 1.2, 0.8, true)).rage();
	static final Move RHINO_CHARGE = mv("scrape", 6.0, 20.0, 140, 56, 1.2f, (self, level, target, t, m) -> {
		if (t % 5 == 1 && t < 20) level.sendParticles(ParticleTypes.CAMPFIRE_COSY_SMOKE, self.getX(), self.getY() + 0.1, self.getZ(), 4, 0.6, 0.05, 0.6, 0.01);
		if (t == 20) self.triggerAnim("moves", "charge");
		charge(self, level, target, t, 20, 54, 0.75, 1.7, 2.4, 0.7, false);
	}).then("recharge", 0.6f, ON_MISS);
	/** missed? skid, turn and go again */
	static final Move RECHARGE = mv("recharge", "charge", 0.0, 99, 0, 36, 0f, (self, level, target, t, m) ->
			charge(self, level, target, t, 4, 34, 0.8, 1.7, 2.4, 0.7, false));
	static final Move GORE = mv("gore", 0.0, 3.6, 70, 16, 1.0f, (self, level, target, t, m) -> {
		if (t == 8) arc(self, level, 3.6, 40, dmg(self, 1.2), 0.5, 1.0);
	});
	/** horn under the prey and fling it into the air */
	static final Move TOSS = mv("toss", 0.0, 3.4, 120, 18, 0.8f, (self, level, target, t, m) -> {
		if (t == 9 && near(self, target, 3.4) && hurt(self, level, target, dmg(self, 1.1))) {
			knock(target, look(self), 0.6, 1.35);
			sound(self, level, SoundEvents.RAVAGER_ATTACK, 1.5f, 0.8f);
		}
	});
	static final Move STOMP = mv("stomp", 0.0, 6.0, 140, 30, 0.9f, (self, level, target, t, m) -> {
		if (t < 13 && t % 3 == 0) ring(level, self.position(), 6.5, ParticleTypes.CRIT, 30);
		if (t == 13) { level.sendParticles(ParticleTypes.EXPLOSION, self.getX(), self.getY() + 0.1, self.getZ(), 3, 1.2, 0, 1.2, 0);
			sound(self, level, SoundEvents.GENERIC_EXPLODE.value(), 1.0f, 0.6f); }
		shockwave(self, level, t, 13, 10, 1.0, 7.0, dmg(self, 1.0), 1.0, 0.6, true);
	});

	// ================================================================== GRIZZLY / GORILLA
	static final Move BEAR_SLAM = mv("slam", 0.0, 4.5, 110, 28, 1.0f, (self, level, target, t, m) -> {
		if (t == 4) sound(self, level, SoundEvents.POLAR_BEAR_WARNING, 1.8f, 0.6f);
		if (t > 4 && t < 19 && t % 3 == 0) ring(level, self.position(), 5.0, ParticleTypes.CRIT, 26);
		if (t == 19) {
			level.sendParticles(ParticleTypes.EXPLOSION, self.getX(), self.getY() + 0.2, self.getZ(), 3, 1.5, 0.1, 1.5, 0);
			sound(self, level, SoundEvents.GENERIC_EXPLODE.value(), 0.8f, 0.7f);
		}
		shockwave(self, level, t, 19, 6, 1.0, 5.5, dmg(self, 1.5), 0.6, 0.7, true);
	});
	static final Move BEAR_SWIPE = mv("swipe", 0.0, 3.8, 50, 20, 1.2f, (self, level, target, t, m) -> {
		if (t == 6 || t == 11) { self.hitIds.clear(); arc(self, level, 3.8, 60, dmg(self, 0.8), 0.7, 0.2); sound(self, level, SoundEvents.PLAYER_ATTACK_SWEEP, 1f, 0.6f); }
	}).then("slam", 0.4f, ALWAYS);
	/** bear hug: crushed and shaken, then flung */
	static final Move HUG = mv("hug", 0.0, 3.0, 160, 44, 1.0f, (self, level, target, t, m) -> {
		if (t == 8 && near(self, target, 3.0)) { self.moveHit = true; sound(self, level, SoundEvents.POLAR_BEAR_WARNING, 1.6f, 0.5f); }
		if (!self.moveHit || t < 8) return;
		if (t < 38) {
			hold(self, target, 0.6);
			target.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 10, 4), self);
			if (t % 10 == 8) { hurt(self, level, target, dmg(self, 0.5)); level.sendParticles(ParticleTypes.DAMAGE_INDICATOR, target.getX(), target.getY() + 1, target.getZ(), 4, 0.3, 0.3, 0.3, 0.1); }
		}
		if (t == 38) { hurt(self, level, target, dmg(self, 0.7)); knock(target, look(self), 1.6, 0.7); sound(self, level, SoundEvents.RAVAGER_ATTACK, 1.4f, 0.7f); }
	});
	static final Move BEAR_ROAR = mv("roar", 0.0, 14.0, 360, 32, 0.6f, (self, level, target, t, m) -> {
		if (t == 6) {
			sound(self, level, SoundEvents.POLAR_BEAR_WARNING, 2.4f, 0.5f);
			for (Player p : players(self, 10)) p.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 100, 0), self);
			self.addEffect(new MobEffectInstance(MobEffects.STRENGTH, 160, 0)); self.addEffect(new MobEffectInstance(MobEffects.RESISTANCE, 160, 0));
		}
	});
	/** rage: bull rush into a swipe */
	static final Move RUSH = mv("rush", 4.0, 14.0, 160, 32, 1.0f, (self, level, target, t, m) ->
			charge(self, level, target, t, 3, 30, 0.55, 1.1, 1.4, 0.4, false)).then("swipe", 0.8f, ON_HIT).rage();
	static final Move CHEST_BEAT = mv("beat", 0.0, 14.0, 300, 34, 0.7f, (self, level, target, t, m) -> {
		if (t >= 6 && t <= 28 && t % 4 == 2) sound(self, level, SoundEvents.NOTE_BLOCK_BASEDRUM.value(), 2.0f, 0.55f);
		if (t == 28) { self.addEffect(new MobEffectInstance(MobEffects.STRENGTH, 200, 1)); self.addEffect(new MobEffectInstance(MobEffects.RESISTANCE, 200, 0));
			for (Player p : players(self, 10)) p.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 60, 0), self); }
	}).then("leap", 0.5f, ALWAYS);
	/** ground pound: three shockwave rings roll outward - jump each one */
	static final Move POUND = mv("pound", 0.0, 7.0, 100, 36, 1.0f, (self, level, target, t, m) -> {
		if (t < 13 && t % 3 == 0) ring(level, self.position(), 3.0, ParticleTypes.CRIT, 20);
		if (t == 13 || t == 19 || t == 25) {
			self.hitIds.clear();
			level.sendParticles(ParticleTypes.EXPLOSION, self.getX(), self.getY() + 0.2, self.getZ(), 3, 1.2, 0.1, 1.2, 0);
			sound(self, level, SoundEvents.GENERIC_EXPLODE.value(), 0.9f, 0.6f + (t - 13) * 0.02f);
		}
		shockwave(self, level, t, 13, 8, 1.0, 8.0, dmg(self, 0.9), 0.8, 0.6, true);
		shockwave(self, level, t, 19, 8, 1.0, 8.0, dmg(self, 0.9), 0.8, 0.6, true);
		shockwave(self, level, t, 25, 8, 1.0, 8.0, dmg(self, 0.9), 0.8, 0.6, true);
	});
	static final Move THROW = mv("throw", 0.0, 3.2, 120, 22, 0.9f, (self, level, target, t, m) -> {
		if (t == 6 && near(self, target, 3.2)) self.moveHit = true;
		if (self.moveHit && t > 6 && t < 12) hold(self, target, 0.8);
		if (self.moveHit && t == 12) {
			hurt(self, level, target, dmg(self, 1.0));
			Vec3 l = Vec3.directionFromRotation(0, self.getYRot() + 40);
			target.setDeltaMovement(l.x * 2.0, 0.9, l.z * 2.0); target.syncVelocity = true;
			sound(self, level, SoundEvents.RAVAGER_ROAR, 1.2f, 1.4f);
		}
	});
	/** leap through the air and hammer down where the prey stands */
	static final Move LEAP = mv("leap", 4.0, 14.0, 160, 34, 1.0f, (self, level, target, t, m) -> {
		if (t == 8) { leapTo(self, target, 0.85); sound(self, level, SoundEvents.RAVAGER_ROAR, 1.6f, 0.9f); self.marks.clear(); self.marks.add(target.position()); }
		if (t > 8 && t < 17 && !self.marks.isEmpty()) ring(level, self.marks.get(0), 2.5, ParticleTypes.CRIT, 18);
		if (t > 12 && self.onGround() && !self.moveHit) {
			self.moveHit = true;
			level.sendParticles(ParticleTypes.EXPLOSION, self.getX(), self.getY() + 0.1, self.getZ(), 5, 1.4, 0, 1.4, 0);
			sound(self, level, SoundEvents.GENERIC_EXPLODE.value(), 1.1f, 0.6f);
			self.marks.clear(); self.marks.add(new Vec3(t, 0, 0));
		}
		if (self.moveHit && !self.marks.isEmpty()) {
			int t0 = (int) self.marks.get(0).x;
			shockwave(self, level, t, t0, 7, 0.5, 5.0, dmg(self, 1.4), 1.2, 0.8, true);
		}
	});
	/** rage: flurry of hammer-fists */
	static final Move BARRAGE = mv("barrage", 0.0, 3.6, 120, 34, 1.2f, (self, level, target, t, m) -> {
		if (t >= 4 && t <= 26 && (t - 4) % 4 == 0) {
			self.hitIds.clear();
			arc(self, level, 3.6, 55, dmg(self, 0.55), t >= 26 ? 2.0 : 0.15, t >= 26 ? 0.7 : 0.05);
			sound(self, level, SoundEvents.PLAYER_ATTACK_STRONG, 1.2f, 0.6f + t * 0.01f);
			Vec3 l = look(self);
			level.sendParticles(ParticleTypes.CRIT, self.getX() + l.x * 1.8, self.getY() + 0.6, self.getZ() + l.z * 1.8, 8, 0.4, 0.2, 0.4, 0.2);
		}
	}).rage();

	// ================================================================== COBRA / SCORPION
	static final Move STRIKE = mv("strike", 1.5, 6.0, 40, 12, 1.4f, (self, level, target, t, m) -> {
		if (t == 4) { leap(self, target, 0.9, 0.15); sound(self, level, SoundEvents.SILVERFISH_AMBIENT, 1.2f, 0.5f); }
		lungeHit(self, level, target, t, 4, 1.8, 1.3, new MobEffectInstance(MobEffects.POISON, 160, 1));
	}).then("strike2", 0.4f, ALWAYS);
	static final Move STRIKE2 = mv("strike2", "strike", 0.0, 99, 0, 12, 0f, (self, level, target, t, m) -> {
		if (t == 3) { leap(self, target, 1.0, 0.15); sound(self, level, SoundEvents.SILVERFISH_AMBIENT, 1.2f, 0.7f); }
		lungeHit(self, level, target, t, 3, 1.8, 1.1, new MobEffectInstance(MobEffects.POISON, 120, 1));
	});
	static final Move SPIT = mv("spit", 3.0, 9.0, 140, 18, 1.0f, (self, level, target, t, m) -> {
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
	}).then("strike", 0.5f, ALWAYS);
	/** hood flare: a terrifying hiss, then spit */
	static final Move FLARE = mv("flare", 0.0, 8.0, 260, 26, 0.7f, (self, level, target, t, m) -> {
		if (t == 6) {
			sound(self, level, SoundEvents.SILVERFISH_HURT, 2.0f, 0.4f);
			for (Player p : players(self, 8)) { p.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 120, 0), self); p.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 40, 1), self); }
			self.addEffect(new MobEffectInstance(MobEffects.RESISTANCE, 80, 1));
		}
	}).then("spit", 0.6f, ALWAYS);
	static final Move PINCH = mv("pinch", 0.0, 3.6, 50, 16, 1.2f, (self, level, target, t, m) -> {
		if (t == 6 && near(self, target, 3.6)) {
			self.moveHit = true;
			hurt(self, level, target, dmg(self, 1.0));
			target.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 50, 3), self);
			sound(self, level, SoundEvents.SPIDER_HURT, 1f, 0.5f);
		}
		if (self.moveHit && t > 6) hold(self, target, 0.8);
	}).then("sting", 0.8f, ON_HIT);
	static final Move STING = mv("sting", 0.0, 4.6, 80, 18, 1.0f, (self, level, target, t, m) -> {
		if (t == 10 && near(self, target, 4.6) && hurt(self, level, target, dmg(self, 1.25))) {
			target.addEffect(new MobEffectInstance(MobEffects.POISON, 120, 1), self);
			target.addEffect(new MobEffectInstance(MobEffects.WITHER, 60, 0), self);
			sound(self, level, SoundEvents.BEE_STING, 1.2f, 0.5f);
		}
	});
	/** tail sweep: spins and hits everything around it */
	static final Move SWEEP = mv("sweep", 0.0, 4.0, 90, 20, 0.8f, (self, level, target, t, m) -> {
		if (t == 5 || t == 10) {
			self.hitIds.clear();
			for (Player p : players(self, 4.0)) if (hurt(self, level, p, dmg(self, 0.9))) knock(p, flat(p.position().subtract(self.position())), 1.3, 0.35);
			ring(level, self.position(), 3.0, ParticleTypes.SWEEP_ATTACK, 8);
			sound(self, level, SoundEvents.PLAYER_ATTACK_SWEEP, 1.0f, 0.5f);
		}
	});
	/** dig under the sand, tunnel to the prey, burst up beneath it */
	static final Move BURROW = mv("burrow", 4.0, 16.0, 260, 60, 1.0f, (self, level, target, t, m) -> {
		if (t < 12) { if (t % 2 == 0) level.sendParticles(ParticleTypes.CAMPFIRE_COSY_SMOKE, self.getX(), self.getY() + 0.1, self.getZ(), 4, 0.6, 0.05, 0.6, 0.02);
			if (t == 2) sound(self, level, SoundEvents.SPIDER_AMBIENT, 1.2f, 0.5f); }
		if (t == 12) self.setInvisible(true);
		if (t > 12 && t < 48) {
			Vec3 d = flat(target.position().subtract(self.position()));
			self.setDeltaMovement(d.x * 0.35, self.getDeltaMovement().y, d.z * 0.35);
			if (t % 2 == 0) level.sendParticles(ParticleTypes.CAMPFIRE_COSY_SMOKE, self.getX(), self.getY() + 0.1, self.getZ(), 3, 0.4, 0.02, 0.4, 0.01);
		}
		if (t == 44) ring(level, target.position(), 1.6, ParticleTypes.CRIT, 16);
		if (t == 50) {
			self.teleportTo(target.getX(), target.getY(), target.getZ());
			self.setInvisible(false);
			level.sendParticles(ParticleTypes.EXPLOSION, self.getX(), self.getY() + 0.3, self.getZ(), 3, 0.8, 0.2, 0.8, 0);
			for (Player p : players(self, 2.4)) if (hurt(self, level, p, dmg(self, 1.4))) knock(p, flat(p.position().subtract(self.position())), 0.5, 1.0);
			sound(self, level, SoundEvents.GENERIC_EXPLODE.value(), 0.8f, 1.2f);
		}
	}).then("sting", 0.6f, ALWAYS).water(2);

	// ================================================================== CROCODILE / SHARK
	static final Move CROC_LUNGE = mv("lunge", 1.5, 7.0, 50, 14, 1.4f, (self, level, target, t, m) -> {
		if (t == 4) { leap(self, target, 1.1, 0.2); sound(self, level, SoundEvents.TURTLE_AMBIENT_LAND, 1.4f, 0.5f); }
		lungeHit(self, level, target, t, 4, 2.0, 1.4, null);
	}).then("roll", 0.5f, ON_HIT);
	static final Move DEATH_ROLL = mv("roll", 0.0, 2.6, 160, 42, 0.8f, (self, level, target, t, m) -> {
		if (t == 2 && near(self, target, 2.6)) { self.moveHit = true; sound(self, level, SoundEvents.GENERIC_SPLASH, 1.5f, 0.6f); }
		if (!self.moveHit || t < 2 || t > 40) return;
		hold(self, target, 0.9);
		target.addEffect(new MobEffectInstance(MobEffects.SLOWNESS, 10, 4), self);
		if (t % 10 == 0) { hurt(self, level, target, dmg(self, 0.55));
			level.sendParticles(ParticleTypes.SPLASH, self.getX(), self.getY() + 0.6, self.getZ(), 30, 0.8, 0.3, 0.8, 0.2); }
	});
	/** prey behind or beside it? the tail whips round */
	static final Move TAILWHIP = mv("tailwhip", 0.0, 4.5, 70, 18, 1.6f, (self, level, target, t, m) -> {
		if (t == 9) {
			for (Player p : players(self, 4.5)) {
				Vec3 to = flat(p.position().subtract(self.position()));
				if (to.dot(look(self)) > 0.3) continue;
				if (hurt(self, level, p, dmg(self, 1.0))) knock(p, to, 1.6, 0.4);
			}
			sound(self, level, SoundEvents.PLAYER_ATTACK_KNOCKBACK, 1.2f, 0.5f);
		}
	}).when((self, target) -> flat(target.position().subtract(self.position())).dot(look(self)) < 0.2);
	/** from the water: sink, then explode out at the prey */
	static final Move CROC_AMBUSH = mv("ambush", 3.0, 12.0, 200, 26, 2.0f, (self, level, target, t, m) -> {
		if (t < 10) { self.setDeltaMovement(0, -0.04, 0); if (t % 3 == 0) level.sendParticles(ParticleTypes.BUBBLE, self.getX(), self.getY() + 0.5, self.getZ(), 6, 0.6, 0.2, 0.6, 0.02); }
		if (t == 11) { leapTo(self, target, 0.55); level.sendParticles(ParticleTypes.SPLASH, self.getX(), self.getY() + 0.8, self.getZ(), 80, 1, 0.5, 1, 0.3);
			sound(self, level, SoundEvents.GENERIC_SPLASH, 1.8f, 0.5f); }
		lungeHit(self, level, target, t, 11, 2.4, 1.8, new MobEffectInstance(MobEffects.SLOWNESS, 40, 2));
	}).then("roll", 0.8f, ON_HIT).water(1);
	static final Move RAM = mv("ram", "swing", 2.0, 9.0, 60, 18, 1.2f, (self, level, target, t, m) -> {
		if (t == 6) { Vec3 d = target.position().add(0, 0.5, 0).subtract(self.position()).normalize().scale(1.4);
			self.setDeltaMovement(d); self.syncVelocity = true; sound(self, level, SoundEvents.GENERIC_SPLASH, 1.2f, 0.7f); }
		if (t > 6 && !self.moveHit && near(self, target, 2.0)) {
			self.moveHit = true;
			if (hurt(self, level, target, dmg(self, 1.3))) knock(target, flat(target.position().subtract(self.position())), 1.0, 0.2);
		}
	}).then("frenzy", 0.5f, ON_HIT).water(1);
	/** smells blood: a whirl of bites */
	static final Move FRENZY = mv("frenzy", "swing", 0.0, 99, 0, 30, 0f, (self, level, target, t, m) -> {
		if (!near(self, target, 3.0) || t > 26) return;
		hold(self, target, 0.7);
		if (t % 7 == 3) { hurt(self, level, target, dmg(self, 0.45)); self.triggerAnim("moves", "swing");
			level.sendParticles(ParticleTypes.DAMAGE_INDICATOR, target.getX(), target.getY() + 0.8, target.getZ(), 4, 0.3, 0.3, 0.3, 0.1); }
	});

	// ================================================================== tables
	private static final Map<WildBeast.Kind, List<Move>> TABLE = new HashMap<>();
	static {
		TABLE.put(WildBeast.Kind.LION, List.of(POUNCE, SWIPE, ROAR, RAKE.rageCopy(), PIN, BITE));
		TABLE.put(WildBeast.Kind.LIONESS, List.of(POUNCE, HAMSTRING, SWIPE, RAKE.rageCopy(), PIN, BITE));
		TABLE.put(WildBeast.Kind.TIGER, List.of(AMBUSH, RAKE, POUNCE_BIG, SWIPE, TIGER_ROAR, PIN, BITE));
		TABLE.put(WildBeast.Kind.HIPPO, List.of(CHOMP, HIPPO_CHARGE, GAPE, TRAMPLE, CHOMP2));
		TABLE.put(WildBeast.Kind.RHINO, List.of(RHINO_CHARGE, GORE, TOSS, STOMP, RECHARGE));
		TABLE.put(WildBeast.Kind.GRIZZLY, List.of(BEAR_SWIPE, BEAR_SLAM, HUG, BEAR_ROAR, RUSH));
		TABLE.put(WildBeast.Kind.GORILLA, List.of(POUND, THROW, LEAP, CHEST_BEAT, BARRAGE));
		TABLE.put(WildBeast.Kind.COBRA, List.of(STRIKE, SPIT, FLARE, STRIKE2));
		TABLE.put(WildBeast.Kind.SCORPION, List.of(PINCH, STING, SWEEP, BURROW));
		TABLE.put(WildBeast.Kind.CROCODILE, List.of(CROC_LUNGE, TAILWHIP, CROC_AMBUSH, DEATH_ROLL));
		TABLE.put(WildBeast.Kind.KRAKEN, List.of(GRAB, SLAM, ERUPT, INK, WHIRL, WAVE, DRAG));
		TABLE.put(WildBeast.Kind.SHARK, List.of(RAM, FRENZY));
	}

	public static List<Move> movesFor(WildBeast.Kind k) { return TABLE.getOrDefault(k, List.of()); }

	/** distinct animation names this kind triggers */
	public static List<String> animsFor(WildBeast.Kind k) {
		List<String> out = new ArrayList<>();
		for (Move m : movesFor(k)) if (!out.contains(m.anim)) out.add(m.anim);
		if (k == WildBeast.Kind.RHINO && !out.contains("charge")) out.add("charge");
		return out;
	}

	public static Spacing spacing(WildBeast.Kind k) {
		return switch (k) {
			case LION, LIONESS, TIGER, SHARK, KRAKEN -> Spacing.CIRCLE;
			case COBRA -> Spacing.RETREAT;
			default -> Spacing.NONE;
		};
	}

	static double circleRadius(WildBeast.Kind k) {
		return switch (k) { case KRAKEN -> 10; case SHARK -> 6; case TIGER -> 8; default -> 6.5; };
	}

	// ================================================================== goals
	/** runs one move (and its combo chain) at a time; outranks plain melee */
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

		private boolean rage() { return this.self.getHealth() < this.self.getMaxHealth() * 0.5f; }

		@Override
		public boolean canUse() {
			cool();
			LivingEntity target = this.self.getTarget();
			if (this.self.isTamed() || this.self.isVehicle()) return false;   // area moves would hit the owner
			if (this.moves.isEmpty() || target == null || !target.isAlive() || this.self.tickCount % 4 != 0) return false;
			if (this.self.kind().water == 1 && !this.self.isInWater()) return false;
			boolean rage = rage();
			if (this.self.getRandom().nextFloat() > (rage ? 0.6f : 0.4f)) return false;
			double d = this.self.distanceTo(target) - this.self.getBbWidth() / 2;
			float total = 0;
			float[] w = new float[this.moves.size()];
			for (int i = 0; i < this.moves.size(); i++) {
				Move m = this.moves.get(i);
				if (m.weight <= 0 || this.cooldowns[i] > 0 || d < m.minRange || d > m.maxRange) continue;
				if (m.rageOnly && !rage) continue;
				if (m.water == 1 && !this.self.isInWater()) continue;
				if (m.water == 2 && this.self.isInWater()) continue;
				if (m.cond != null && !m.cond.test(this.self, target)) continue;
				w[i] = m.weight * (m.rageOnly ? 1.5f : 1f); total += w[i];
			}
			if (total <= 0) return false;
			float r = this.self.getRandom().nextFloat() * total;
			for (int i = 0; i < w.length; i++) {
				if (w[i] <= 0) continue;
				r -= w[i];
				if (r <= 0) { this.current = this.moves.get(i); this.cooldowns[i] = rage ? this.current.cooldown / 2 : this.current.cooldown; return true; }
			}
			return false;
		}

		@Override public boolean canContinueToUse() { return this.current != null && this.t < this.current.length && this.self.isAlive(); }
		@Override public boolean requiresUpdateEveryTick() { return true; }

		private void begin(Move m) {
			this.current = m;
			this.t = 0;
			this.self.moveHit = false;
			this.self.hitIds.clear();
			this.self.getNavigation().stop();
			this.self.triggerAnim("moves", m.anim);
		}

		@Override public void start() { begin(this.current); }

		@Override
		public void tick() {
			this.t++;
			cool();
			LivingEntity target = this.self.getTarget();
			if (target == null || !target.isAlive() || !(this.self.level() instanceof ServerLevel level)) { this.t = 9999; return; }
			this.self.getLookControl().setLookAt(target, 30f, 30f);
			if (this.t < 8) this.self.setYRot(this.self.yBodyRot);
			this.current.step.tick(this.self, level, target, this.t, this.current);
			if (this.t >= this.current.length && this.current.next != null) {
				Move m = this.current;
				boolean ok = m.nextWhen == ALWAYS || (m.nextWhen == ON_HIT) == this.self.moveHit;
				if (ok && this.self.getRandom().nextFloat() < m.nextChance * (rage() ? 1.25f : 1f)) {
					for (Move f : this.moves) if (f.id.equals(m.next)) { begin(f); break; }
				}
			}
		}

		@Override
		public void stop() {
			if (this.self.isInvisible()) this.self.setInvisible(false);
			this.current = null;
			Spacing sp = spacing(this.self.kind());
			if (sp != Spacing.NONE) this.self.recover = 20 + this.self.getRandom().nextInt(30);
		}
	}

	/** between attacks: circle the prey (cats, sharks, kraken) or back off (cobra) */
	public static final class SpacingGoal extends Goal {
		private final WildBeast self;
		private final Spacing style;
		private int time, dir = 1;

		public SpacingGoal(WildBeast self) {
			this.self = self;
			this.style = spacing(self.kind());
			this.setFlags(EnumSet.of(Flag.MOVE, Flag.LOOK));
		}

		@Override
		public boolean canUse() {
			if (this.style == Spacing.NONE || this.self.isTamed()) return false;
			LivingEntity target = this.self.getTarget();
			if (target == null || !target.isAlive()) return false;
			if (this.self.kind().water == 1 && !this.self.isInWater()) return false;
			if (this.self.recover > 0) return true;
			double d = this.self.distanceTo(target);
			return this.style == Spacing.CIRCLE && d > 4 && d < 16 && this.self.getRandom().nextInt(60) == 0;
		}

		@Override
		public void start() {
			this.time = this.self.recover > 0 ? this.self.recover : 40 + this.self.getRandom().nextInt(40);
			this.dir = this.self.getRandom().nextBoolean() ? 1 : -1;
		}

		@Override public boolean canContinueToUse() { return this.time > 0 && this.self.getTarget() != null && this.self.getTarget().isAlive(); }
		@Override public boolean requiresUpdateEveryTick() { return true; }

		@Override
		public void tick() {
			this.time--;
			if (this.self.recover > 0) this.self.recover--;
			LivingEntity target = this.self.getTarget();
			if (target == null) return;
			this.self.getLookControl().setLookAt(target, 30f, 30f);
			if (this.time % 5 != 0) return;
			Vec3 from = target.position();
			Vec3 off = this.self.position().subtract(from).multiply(1, 0, 1);
			if (off.lengthSqr() < 1e-3) off = new Vec3(1, 0, 0);
			double ang = Math.atan2(off.z, off.x);
			Vec3 goal;
			if (this.style == Spacing.CIRCLE) {
				double r = circleRadius(this.self.kind());
				ang += this.dir * 0.6;
				goal = from.add(Math.cos(ang) * r, 0, Math.sin(ang) * r);
			} else {
				goal = from.add(off.normalize().scale(6.0));
			}
			double y = this.self.kind().water == 1 ? target.getY() : goal.y;
			this.self.getNavigation().moveTo(goal.x, y, goal.z, this.style == Spacing.CIRCLE ? 1.05 : 1.2);
		}

		@Override public void stop() { this.self.recover = 0; this.self.getNavigation().stop(); }
	}
}
