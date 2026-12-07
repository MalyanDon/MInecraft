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

	public static List<Move> movesFor(WildBeast.Kind k) {
		return switch (k) {
			case LION -> List.of(POUNCE, SWIPE, ROAR);
			case KRAKEN -> List.of(GRAB, SLAM, INK, WHIRL);
			default -> List.of();
		};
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
