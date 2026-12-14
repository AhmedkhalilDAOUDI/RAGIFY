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

test('no two orb states look alike: dots or brightness differ between every pair', () => {
  const dots = sphere(240);
  const frames = Object.fromEntries(STATES.map(s => [s, [0.4, 1.3, 2.9].flatMap(t => dots.map((d, i) => target(s, d, i, t)))]));
  for (let a = 0; a < STATES.length; a++) for (let b = a + 1; b < STATES.length; b++) {
    const [p, q] = [frames[STATES[a]], frames[STATES[b]]];
    const diff = p.reduce((sum, v, k) => sum + Math.hypot(v[0] - q[k][0], v[1] - q[k][1], v[2] - q[k][2]) + Math.abs(v[3] - q[k][3]), 0) / p.length;
    assert.ok(diff > 0.12, `${STATES[a]} vs ${STATES[b]}: ${diff.toFixed(3)}`);
  }
});
