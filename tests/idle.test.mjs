import assert from 'node:assert/strict'
import test from 'node:test'
import { IdleMotion, sampleIdleGesture } from '../src/three/idle.ts'
import { Cloth } from '../src/three/cloth.ts'

test('idle performs distinct gestures with breathing room between them', () => {
  const idle = new IdleMotion(() => 0.4)
  const starts = []
  let previous = null
  let endedAt = 0
  for (let frame = 0; frame < 50 * 60; frame++) {
    const t = frame / 60
    const pose = idle.step(1 / 60, true, false)
    assert.ok(Object.values(pose).every(Number.isFinite))
    assert.ok(Math.abs(pose.x) < 0.18 && Math.abs(pose.y) < 0.15)
    if (idle.gesture && !previous) {
      assert.ok(t - endedAt > (starts.length ? 5 : 4), 'quiet time before a performance')
      starts.push(idle.gesture)
    }
    if (!idle.gesture && previous) endedAt = t
    previous = idle.gesture
  }
  assert.deepEqual(starts.slice(0, 3), ['peek', 'hop', 'wave'])
  assert.notEqual(starts[2], starts[3], 'consecutive gestures should differ')
})

test('interaction preserves momentum before settling; reduced motion stops exactly', () => {
  const idle = new IdleMotion(() => 0.4)
  for (let i = 0; i < 7 * 60; i++) idle.step(1 / 60, true, false)
  const before = { ...idle.pose }
  assert.ok(Math.abs(before.x) > 0.05)
  idle.step(1 / 60, true, true)
  assert.equal(idle.gesture, null)
  assert.ok(Math.abs(idle.pose.x - before.x) < 0.005, 'interruption must not snap the body home')
  for (let i = 0; i < 120; i++) idle.step(1 / 60, true, true)
  assert.ok(Object.values(idle.pose).every(v => Math.abs(v) < 0.001))
  for (let i = 0; i < 7 * 60; i++) idle.step(1 / 60, true, false)
  idle.step(1 / 60, true, false, true)
  assert.ok(Object.values(idle.pose).every(v => v === 0))
  assert.ok(Object.values(idle.velocity).every(v => v === 0))
  for (let i = 0; i < 600; i++) idle.step(1 / 60, false, false)
  assert.equal(idle.gesture, null, 'scrolling and the intro must suppress idle gestures')
})

test('corner waves and opposing inertial loads preserve the face and flat landing', () => {
  const cloth = new Cloth(24, 30, 2.4, 3.1)
  const target = new Float32Array(3)
  for (let i = 0; i < 8 * 60; i++) {
    cloth.gestureCorner = sampleIdleGesture('wave', i / 60).corner
    Object.assign(cloth.inertia, { x: Math.sin(i / 18) * 6, y: Math.cos(i / 18) * 6, z: Math.sin(i / 18) * 6 })
    cloth.step(1 / 60, 0, null, false)
    assert.ok(cloth.pos.every(Number.isFinite))
    const j = 23, x = 12, k = (j * cloth.nx + x) * 3
    cloth.floatTarget(x, j, target)
    assert.ok(Math.hypot(...target.map((v, axis) => v - cloth.pos[k + axis])) < 0.2)
  }
  const rect = { x: -4, y: 2.5, w: 8, h: 5 }
  cloth.gestureCorner = 1.8
  for (let i = 0; i <= 90; i++) cloth.step(1 / 60, i / 90, rect, false)
  for (let j = 0; j < cloth.ny; j++) for (let x = 0; x < cloth.nx; x++) {
    const k = (j * cloth.nx + x) * 3
    assert.ok(Math.abs(cloth.pos[k] - (rect.x + x / (cloth.nx - 1) * rect.w)) < 1e-5)
    assert.ok(Math.abs(cloth.pos[k + 1] - (rect.y - (1 - j / (cloth.ny - 1)) * rect.h)) < 1e-5)
    assert.equal(cloth.pos[k + 2], 0)
  }
})
