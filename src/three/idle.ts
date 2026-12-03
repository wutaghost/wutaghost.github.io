/** Idle gestures describe an intention; a damped body follows it. Distances are
 * fractions of the paper size, rotations are radians, and time is in seconds. */
export type IdleGesture = 'peek' | 'hop' | 'wave'
export type IdlePose = {
  x: number; y: number; roll: number; yaw: number; pitch: number
  corner: number; lookX: number; lookY: number
}

const neutral = (): IdlePose => ({ x: 0, y: 0, roll: 0, yaw: 0, pitch: 0, corner: 0, lookX: 0, lookY: 0 })
const axes = Object.keys(neutral()) as (keyof IdlePose)[]
const sequence: IdleGesture[] = ['peek', 'hop', 'wave']
const durations: Record<IdleGesture, number> = { peek: 6.2, hop: 5.2, wave: 6.3 }

/** A continuous rise and fall with zero velocity and acceleration at both ends.
 * Overlapping these arcs avoids stopping at each intermediate pose. */
function arc(t: number, start: number, duration: number) {
  const p = (t - start) / duration
  return p <= 0 || p >= 1 ? 0 : Math.sin(p * Math.PI) ** 3
}

export function sampleIdleGesture(gesture: IdleGesture, t: number): IdlePose {
  const p = neutral()
  if (gesture === 'peek') {
    // The eyes notice something first; the head leans towards it, then drifts home.
    p.lookX = -0.85 * arc(t, 0, 4.3)
    p.lookY = 0.15 * arc(t, 0.2, 3.8)
    p.x = -0.13 * arc(t, 0.25, 4.9)
    p.y = 0.025 * arc(t, 0.5, 4.9)
    p.roll = 0.17 * arc(t, 0.5, 5.0)
    p.yaw = -0.23 * arc(t, 0.4, 4.8)
  } else if (gesture === 'hop') {
    // A slight dip precedes a buoyant arc. The landing has one small after-sway.
    p.y = -0.025 * arc(t, 0, 1.35) + 0.115 * arc(t, 0.65, 2.8) - 0.012 * arc(t, 3.1, 1.4)
    p.x = 0.035 * arc(t, 0.7, 3.4)
    p.roll = -0.055 * arc(t, 0.7, 2.6) + 0.035 * arc(t, 2.5, 2.1)
    p.pitch = 0.045 * arc(t, 0, 1.4) - 0.075 * arc(t, 0.9, 2.6)
    p.corner = 0.6 * arc(t, 1.0, 2.7)
    p.lookY = -0.4 * arc(t, 0, 1.1) + 0.5 * arc(t, 0.7, 2.3)
  } else {
    // Two unequal waves overlap the turn, instead of moving the whole body twice.
    p.x = 0.065 * arc(t, 0.2, 5.0)
    p.y = 0.02 * arc(t, 0.4, 5.0)
    p.yaw = -0.28 * arc(t, 0.3, 5.1)
    p.roll = -0.10 * arc(t, 0.55, 4.8)
    p.corner = 1.5 * arc(t, 0.9, 1.55) + 1.1 * arc(t, 2.2, 1.85)
    p.lookX = -0.45 * arc(t, 0, 4.7)
  }
  return p
}

export class IdleMotion {
  pose = neutral()
  velocity = neutral()
  acceleration = neutral()
  gesture: IdleGesture | null = null
  elapsed = 0
  private quiet = 4.5
  private count = 0
  private previous: IdleGesture | null = null
  private amplitude = 1
  private random: () => number

  constructor(random: () => number = Math.random) { this.random = random }

  step(dt: number, allowed: boolean, interacting: boolean, reducedMotion = false) {
    // Only visible render time advances this clock; resuming a tab cannot skip a gesture.
    dt = Math.max(0, Math.min(dt, 0.1))
    let target = neutral()
    if (!allowed || interacting || reducedMotion) {
      this.gesture = null
      this.elapsed = 0
      this.quiet = 4.5
    } else if (this.gesture) {
      this.elapsed += dt
      target = sampleIdleGesture(this.gesture, this.elapsed)
      for (const axis of axes) target[axis] *= this.amplitude
      if (this.elapsed >= durations[this.gesture]) {
        this.previous = this.gesture
        this.gesture = null
        this.quiet = 6 + this.random() * 5
      }
    } else {
      this.quiet -= dt
      if (this.quiet <= 0) {
        const choices = sequence.filter(g => g !== this.previous)
        this.gesture = this.count < sequence.length ? sequence[this.count] : choices[Math.floor(this.random() * choices.length)]
        this.count++
        this.elapsed = 0
        this.amplitude = 0.9 + this.random() * 0.15
      }
    }

    if (reducedMotion) {
      this.pose = neutral()
      this.velocity = neutral()
      this.acceleration = neutral()
      return this.pose
    }
    if (!dt) return this.pose

    // Carry velocity through interruptions. Eyes respond first, rotations trail
    // the translation, and a nearly critical spring prevents rubbery bouncing.
    const steps = Math.ceil(dt * 120), h = dt / steps
    for (const axis of axes) {
      const speedBefore = this.velocity[axis]
      const omega = axis.startsWith('look') ? 13 : axis === 'corner' ? 9 : axis === 'x' || axis === 'y' ? 7 : 5.5
      for (let i = 0; i < steps; i++) {
        const force = omega * omega * (target[axis] - this.pose[axis]) - 1.9 * omega * this.velocity[axis]
        this.velocity[axis] += force * h
        this.pose[axis] += this.velocity[axis] * h
      }
      this.acceleration[axis] = (this.velocity[axis] - speedBefore) / dt
    }
    return this.pose
  }
}
