'use strict';
// Regression checks for exported teaching functions and the fail-closed fixture adapter.
// These sanity checks do not constitute a complete scientific validation.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const scripts = [...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/g)].map(m => m[1]);
function model(marker) {
  const candidates = scripts.filter(source => source.includes(marker));
  assert.equal(candidates.length, 1, `Expected one model: ${marker}`);
  const module = { exports: {} };
  vm.runInNewContext(candidates[0], { module }, { timeout: 2000 });
  return module.exports;
}
const near = (actual, expected) => assert.ok(Math.abs(actual - expected) < 1e-8, `${actual} != ${expected}`);
const rangeError = error => error.name === 'RangeError';

const parcel = model("root=$p('parcelLab')").calculate;
const surface = parcel(24, 18, 0);
near(surface.lcl, 750); near(surface.temperature, 24);
assert.equal(surface.saturated, false);
const condensation = parcel(24, 18, 750);
near(condensation.temperature, condensation.dewpoint);
assert.equal(condensation.saturated, true);
assert.throws(() => parcel(20, 21, 0), rangeError);

const wind = model("root=$('windExperiment')").calculate;
near(wind(35, 0, 1, 4).speed, 0);
const north = wind(35, 1, 1, 4), south = wind(-35, 1, 1, 4);
near(north.u, south.u); near(north.v, -south.v);
assert.ok(north.v < 0 && south.v > 0);
near(wind(0, 1, 0, 1).v, 0);
assert.throws(() => wind(91, 1, 1, 1), rangeError);

const stability = model("root=$('stabilityExperiment')").calculate;
assert.equal(stability(9.8, false, 1000).response, 'neutral');
assert.equal(stability(6, false, 1000).response, 'restoring');
assert.equal(stability(12, false, 1000).response, 'amplifying');

const mountain = model("root=$('mountainExperiment')").calculate;
const parallel = mountain(20, 90, 3, 500);
near(parallel.U, 0); assert.equal(parallel.valid, false);
assert.equal(parallel.displacement(0, 1000), null);

async function fixtures() {
  const sandbox = { window: {}, Response };
  vm.runInNewContext(scripts[0], sandbox, { timeout: 2000 });
  assert.equal(sandbox.window.AEROMET_OFFLINE, true);
  const briefResponse = await sandbox.window.fetch('/demo.json');
  assert.equal(briefResponse.status, 200);
  const brief = await briefResponse.json();
  assert.ok(brief.brief.stations.length > 0);
  const observations = brief.brief.stations.map(station => station.obs).filter(Boolean);
  assert.ok(observations.length > 0);
  assert.ok(observations.every(observation => observation.raw.startsWith('DEMO ')));
  assert.deepEqual(brief.charts, []);
  assert.deepEqual(brief.radar, []);
  for (const endpoint of ['/api/brief', '/api/ai/models', '/api/update/status', 'https://example.com/']) {
    const response = await sandbox.window.fetch(endpoint);
    assert.equal(response.status, 503, `Endpoint must fail closed: ${endpoint}`);
  }
  console.log('PASS: parcel, wind, stability and mountain-wave sanity checks; fictional fixtures and network boundary.');
}
fixtures().catch(error => { console.error(error); process.exitCode = 1; });
