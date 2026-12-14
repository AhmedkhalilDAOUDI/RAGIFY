import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs';

const root = new URL('../', import.meta.url);
const read = path => readFileSync(new URL(path, root), 'utf8');

test('the home page is the new landing: assets, sections, workspace links and old-link redirect', () => {
  const home = read('index.html');
  for (const asset of ['./css/app.css', './css/home.css', './js/home.mjs', './css/demo-banner.css', './js/demo-banner.mjs']) assert.ok(home.includes(asset), asset);
  for (const id of ['top', 'more']) assert.match(home, new RegExp(`id="${id}"`));
  assert.ok((home.match(/href="\/workspace\/" data-start/g) || []).length >= 1);
  assert.ok((home.match(/href="#more" data-more/g) || []).length >= 1);
  assert.doesNotMatch(read('workspace/index.html'), /auth-dialog|id="signin"/);
  assert.match(home, /location\.hash === "#workspace"\) location\.replace\("\/workspace\/"\)/);
  // The orb glides between pages with a cross-document view transition.
  for (const page of [home, read('workspace/index.html')]) assert.match(page, /sessionStorage\.getItem\("ragify-warp"\)/);
});

test('the workspace page loads the new app, its dialogs and its assets', () => {
  const page = read('workspace/index.html');
  assert.match(page, /<body data-page="workspace">/);
  assert.match(page, /href="\.\.\/css\/app\.css"/);
  assert.match(page, /src="\.\.\/js\/workspace\.mjs"/);
  for (const id of ['thread', 'ask-form', 'question', 'graph-view', 'docs', 'history-list', 'delete-dialog', 'popover']) {
    assert.match(page, new RegExp(`id="${id}"`), id);
  }
  // Every id the script looks up exists in the page.
  const script = read('js/workspace.mjs');
  for (const [, id] of script.matchAll(/\$\('([a-z-]+)'\)/g)) assert.match(page, new RegExp(`id="${id}"`), id);
});

test('the gallery links every variant folder, and each has a page and a thumbnail', () => {
  const gallery = read('variants/index.html');
  const folders = readdirSync(new URL('variants/', root)).filter(name => name !== 'shots' && statSync(new URL(`variants/${name}`, root)).isDirectory());
  const pairs = [...gallery.matchAll(/\['([a-z-]+)', '[^']+'\]/g)].map(match => match[1]);
  const templates = pairs.slice(0, 6);
  const linked = new Set([...templates.flatMap(slug => [`${slug}-a`, `${slug}-b`]), ...pairs.slice(6), 'infinity-zoom-directors-cut', 'book-library-directors-cut']);
  assert.equal(folders.length, 29);
  assert.deepEqual([...linked].sort(), folders.sort());
  for (const folder of folders) {
    assert.ok(existsSync(new URL(`variants/${folder}/index.html`, root)), folder);
    assert.ok(existsSync(new URL(`variants/shots/${folder}.jpg`, root)), folder);
  }
});

test('variant pages open the workspace through a path the site still serves', () => {
  for (const folder of readdirSync(new URL('variants/', root))) {
    const page = new URL(`variants/${folder}/index.html`, root);
    if (!existsSync(page)) continue;
    for (const [, href] of readFileSync(page, 'utf8').matchAll(/href="(\/[^"]*)"/g)) assert.ok(['/#workspace', '/workspace/', '/'].includes(href), `${folder}: ${href}`);
  }
});
