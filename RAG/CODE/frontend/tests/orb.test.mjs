import test from 'node:test';
import assert from 'node:assert/strict';
import { STATES, TINT, sphere, target } from '../js/orb.mjs';

test('every orb state places every dot at a finite point near the unit sphere', () => {
  const dots = sphere(120);
  for (const state of STATES) {
    assert.ok(TINT[state], state);
    for (const t of [0, 0.7, 13.3]) {
      dots.forEach((d, i) => {
        const p = target(state, d, i, t);
        assert.equal(p.length, 4);
        assert.ok(p.every(Number.isFinite), `${state} ${i}`);
        assert.ok(Math.hypot(p[0], p[1], p[2]) < 1.6, `${state} radius`);
        assert.ok(p[3] >= 0 && p[3] <= 1.01, `${state} brightness`);
      });
    }
  }
});

test('the sphere is evenly filled from pole to pole', () => {
  const dots = sphere(200);
  assert.ok(dots.every(d => Math.abs(Math.hypot(d.x, d.y, d.z) - 1) < 1e-9));
  assert.ok(dots[0].y > 0.99 && dots.at(-1).y < -0.99);
});
