// Browser-only fake of the RAGIFY API for previewing the workspace with public-style sample data.
// Classic script: it replaces fetch and XMLHttpRequest before the workspace module runs.
(() => {
  const docs = [
    { doc_id: 'd1', title: 'Supplier contract 2025', filename: 'supplier-contract.pdf', chunks: 42, pages: 12, indexed_at: '2026-12-10T10:00:00Z', warnings: [] },
    { doc_id: 'd2', title: 'Warehouse safety handbook', filename: 'safety-handbook.docx', chunks: 88, pages: 31, indexed_at: '2026-12-12T10:00:00Z', warnings: [] },
    { doc_id: 'd3', title: 'Team meeting notes', filename: 'meeting-notes.md', chunks: 9, pages: null, indexed_at: '2026-12-13T10:00:00Z', warnings: [] },
  ];
  const names = ['Delivery window', 'Penalty clause', 'Forklift', 'Fire exit', 'Supplier', 'Inventory audit', 'Night shift', 'Insurance', 'Loading dock', 'Training', 'Invoice', 'Safety officer', 'Quarterly review', 'Pallet', 'Contract renewal', 'Emergency drill', 'Payment terms', 'Spill kit'];
  const nodes = names.map((name, i) => ({ id: `e${i}`, name, type: i % 3 ? 'CONCEPT' : 'ORG', mentions: 2 + (i * 7) % 9, degree: 30 - i,
    docs: i % 5 === 0 ? ['d1', 'd2'] : i % 7 === 0 ? ['d2', 'd3'] : [['d1', 'd2', 'd3'][i % 3]] }));
  const edges = names.slice(1).map((_, i) => ({ source: `e${i}`, target: `e${(i * 5 + 3) % names.length}`, type: 'RELATED_TO', weight: 1 }));
  const passage = (n, title, page, section, text) => ({ number: n, candidate: { title, page, section_path: [section], text } });
  const sources = [
    passage(1, 'Supplier contract 2025', 4, 'Delivery terms', 'Deliveries must arrive within the agreed two-hour delivery window. A late delivery counts once it is more than 30 minutes outside the window.'),
    passage(2, 'Supplier contract 2025', 7, 'Penalties', 'For each late delivery the supplier pays a penalty of 2% of the order value, capped at 10% per calendar month.'),
    passage(3, 'Team meeting notes', null, 'Week 48', 'Three deliveries in November arrived late; finance will apply the penalty clause in the December invoice.'),
  ];
  const answer = 'A delivery is late when it arrives more than 30 minutes outside the agreed two-hour window [1]. Each late delivery costs the supplier 2% of the order value, up to 10% a month [2]. Three deliveries were late in November, and the penalty will be applied on the December invoice [3].';
  const trace = {
    chunks: { 'd1:4': { title: 'Supplier contract 2025', section: 'Delivery terms', excerpt: sources[0].candidate.text },
      'd1:7': { title: 'Supplier contract 2025', section: 'Penalties', excerpt: sources[1].candidate.text },
      'd3:2': { title: 'Team meeting notes', section: 'Week 48', excerpt: sources[2].candidate.text },
      'd2:11': { title: 'Warehouse safety handbook', section: 'Loading dock', excerpt: 'Trucks may only unload at the loading dock during staffed hours.' } },
    dense: [['d1:4', 0.82], ['d1:7', 0.79], ['d2:11', 0.61], ['d3:2', 0.58]],
    sparse: [['d1:7', 9.1, { penalty: 4.2, late: 3.1 }], ['d3:2', 6.4, { late: 3.0 }], ['d1:4', 5.0, { delivery: 2.2 }]],
    fused: [['d1:7', 0.0325], ['d1:4', 0.0318], ['d3:2', 0.0301], ['d2:11', 0.0156]],
    graph: [['d3:2', 0.7, { via: ['Penalty clause'] }]],
    rerank: [['d1:4', 6.2], ['d1:7', 5.8], ['d3:2', 3.1], ['d2:11', -2.4]],
  };
  const json = (body, status = 200) => new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json' } });
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const realFetch = window.fetch.bind(window);
  window.__stub = { fail: null };
  window.fetch = async (url, init = {}) => {
    const path = String(url);
    if (!path.startsWith('/api/')) return realFetch(url, init);
    await sleep(150);
    if (path === '/api/health') return json({ status: 'ok', open_workspace: true, demo_banner: false, max_upload_bytes: 5242880 });
    if (path === '/api/documents') return json(docs);
    if (path.startsWith('/api/documents/')) { docs.splice(docs.findIndex(d => path.endsWith(d.doc_id)), 1); return json({ deleted: true }); }
    if (path.startsWith('/api/graph/entities/')) {
      const n = nodes.find(x => path.endsWith(x.id));
      return json({ ...n, description: `${n.name} as described in the sample documents.`, neighbours: edges.filter(e => e.source === n.id).map(e => ({ name: nodes.find(x => x.id === e.target).name, relation: 'RELATED_TO', direction: 'out' })), passages: [{ title: 'Supplier contract 2025', excerpt: sources[0].candidate.text }] });
    }
    if (path.startsWith('/api/graph')) return json({ nodes, edges, stats: { entities: nodes.length, relations: edges.length, truncated: false } });
    if (path === '/api/query/stream') {
      const req = JSON.parse(init.body);
      if (window.__stub.fail) return json({ detail: 'busy' }, window.__stub.fail);
      const insufficient = /weather|bitcoin/i.test(req.question);
      const enc = new TextEncoder();
      const body = new ReadableStream({ async start(c) {
        const send = (event, data) => c.enqueue(enc.encode(`event: ${event}\ndata: ${JSON.stringify(data)}\n\n`));
        await sleep(1400); send('retrieved', []); await sleep(1100);
        const text = insufficient ? 'INSUFFICIENT_EVIDENCE: None of the documents covers this.' : answer;
        for (const word of text.split(/(?<= )/)) { send('delta', word); await sleep(45); }
        send('final', { question: req.question, mode: req.mode, answer: text, insufficient_evidence: insufficient, sources: insufficient ? [] : sources,
          citations: {}, retrieved: [], timings_s: { retrieve: 0.8, generate: 2.1 }, model: 'sample-model', prompt_version: 'v3', trace: req.research ? trace : undefined });
        c.close();
      } });
      return new Response(body, { status: 200, headers: { 'Content-Type': 'text/event-stream' } });
    }
    return json({ detail: 'not stubbed' }, 404);
  };
  // Uploads: report progress, then a fake index report; nothing is sent anywhere.
  window.XMLHttpRequest = class {
    constructor() { this.upload = {}; this.status = 0; this.responseText = ''; }
    open() {} setRequestHeader() {} getResponseHeader() { return null; }
    send(form) {
      const file = form.get('file');
      setTimeout(() => this.upload.onload?.(), 700);
      setTimeout(() => {
        this.status = 200;
        this.responseText = JSON.stringify({ doc_id: `d${docs.length + 1}`, chunks: 17, duplicate: false });
        docs.push({ doc_id: `d${docs.length + 1}`, title: file.name.replace(/\.\w+$/, ''), filename: file.name, chunks: 17, pages: 3, indexed_at: new Date().toISOString(), warnings: [] });
        this.onload?.();
      }, 2200);
    }
  };
})();
