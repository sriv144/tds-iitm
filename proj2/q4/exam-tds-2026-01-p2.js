var A=Object.defineProperty;var p=(e,a)=>()=>(e&&(a=e(e=0)),a);var g=(e,a)=>{for(var t in a)A(e,t,{get:a[t],enumerable:!0})};var b={};g(b,{default:()=>H});import{html as C}from"https://cdn.jsdelivr.net/npm/lit-html@3/lit-html.js";async function H({user:e,weight:a=12}){let t="q-onion-scrape-server",s="Onion Site Scraping Challenge",l=`./questionData?email=${encodeURIComponent(e.email)}&quizSign=${encodeURIComponent(e.quizSign||"")}&questionId=${encodeURIComponent(t)}`,r=C`
    <div class="mb-3">
      <p class="lead">
        This task requires you to perform <strong>advanced data aggregation</strong> across a simulated Onion network.
      </p>
      
      <div class="alert alert-info">
        <h5>📌 Important: About This Simulation</h5>
        <p>
          This is an <strong>educational simulation</strong> of web scraping and data extraction techniques. The "Onion" reference uses Tor technology, which is a legitimate privacy and censorship-resistance tool used worldwide for:
        </p>
        <ul style="margin: 0.5rem 0;">
          <li>Protecting journalist sources and whistleblowers</li>
          <li>Enabling free speech in censored regions</li>
          <li>Academic research and privacy studies</li>
          <li>Secure communications</li>
        </ul>
        <p style="margin-top: 0.5rem;">
          <strong>Your task:</strong> Extract and aggregate data using scraping techniques—a critical skill in data science, cybersecurity, and competitive intelligence.
        </p>
      </div>

      <div class="alert alert-warning">
        <h5>⚙️ Technical Requirements:</h5>
        <ul>
          <li><strong>Tor Browser:</strong> You'll need Tor Browser to access the challenge website. <a href="https://www.torproject.org/download/" target="_blank">Download Tor Browser</a></li>
          <li><strong>Calculations Required:</strong> You must scrape entire categories or boards to compute sums, averages, and maximums.</li>
          <li><strong>Hidden Data:</strong> Some data may be hidden in HTML attributes (data-*, aria-*) or requires traversing pagination.</li>
          <li><strong>Automation:</strong> Use scraping logic to efficiently extract all relevant items before calculating answers.</li>
          <li><strong>Precision Matters:</strong> Partial correctness is not rewarded. Ensure your calculations are exact.</li>
        </ul>
      </div>
      
      <div class="alert alert-secondary">
        <h5>💡 Scraping Techniques You'll Need:</h5>
        <ul>
          <li><strong>DOM Traversal:</strong> Navigate HTML structure to find specific elements</li>
          <li><strong>Data Extraction:</strong> Parse text, numbers, and attributes from HTML</li>
          <li><strong>Pagination Handling:</strong> Move through multiple pages to collect complete datasets</li>
          <li><strong>Aggregation Logic:</strong> Sum, average, count, or identify maximum values</li>
          <li><strong>Validation:</strong> Cross-check your calculations for accuracy</li>
        </ul>
      </div>

      <iframe
        title="Your assigned tasks"
        src="${l}"
        style="width:100%;height:600px;border:1px solid #dee2e6;border-radius:12px;background:#fff;margin-bottom:1.5rem;"
      ></iframe>

      <div class="alert alert-danger" style="margin: 1.5rem 0;">
        <h5>⚖️ Ethical Use Agreement</h5>
        <p style="margin-bottom: 0.5rem;">
          <strong>This assignment is strictly for educational purposes only.</strong> By participating:
        </p>
        <ul style="margin: 0.5rem 0;">
          <li>You will use these scraping techniques <strong>only on authorized systems</strong> (like this assignment)</li>
          <li>You will <strong>not</strong> scrape websites without permission or in violation of their Terms of Service</li>
          <li>You will <strong>not</strong> use this knowledge for unauthorized access, data theft, or malicious purposes</li>
          <li>You understand that unauthorized scraping, hacking, or misuse of Tor for illegal activities is <strong>illegal and prosecutable</strong></li>
          <li>You will respect privacy laws, data protection regulations (GDPR, CCPA), and ethical guidelines</li>
        </ul>
        <p style="margin-top: 0.5rem; font-weight: bold;">
          Violations of this agreement and applicable laws may result in academic penalties and/or legal consequences.
        </p>
      </div>

      <div class="mb-4">
        <label for="${t}" class="form-label"><strong>Submission Payload (JSON)</strong></label>
        <p class="form-text">Example structure you must follow:</p>
        <pre class="bg-light p-2 rounded"><code>{
  "task1": "450",
  "task2": "12",
  "task3": "4A2B3C... ",
  "task4": "19.99",
  ...
}</code></pre>
        <textarea
          class="form-control font-monospace"
          id="${t}"
          name="${t}"
          rows="15"
          spellcheck="false"
          placeholder='{
  "task1": "...",
  "task2": "...",
  "task3": "...",
  "task4": "...",
  "task5": "...",
  "task6": "...",
  "task7": "...",
  "task8": "...",
  "task9": "...",
  "task10": "...",
  "task11": "...",
  "task12": "..."
}'
        ></textarea>
        <div class="form-text mt-2">
          Submit precisely the keys <code>task1</code> through <code>task12</code>. Your final score is weighted out of ${a}.
        </div>
      </div>
    </div>
  `;return{id:t,title:s,weight:a,question:r,answer:async n=>{let i;try{i=JSON.parse(n)}catch{throw new Error("Your submission must be a valid JSON object.")}let o=await fetch("/backendVerify",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({email:e.email,quizSign:e.quizSign,response:i,weight:a,questionId:t})}),d=await o.json();if(!o.ok)throw new Error(d.error||"Unable to verify answers.");return d}}}var w=p(()=>{"use strict"});var v={};g(v,{default:()=>E});import{html as Y}from"https://cdn.jsdelivr.net/npm/lit-html@3/lit-html.js";async function E({user:e,weight:a=1}){let t="q-crypto-transfers-server",s="Blockchains in Practice: The Precision Transfer",l=`./questionData?email=${encodeURIComponent(e.email)}&quizSign=${encodeURIComponent(e.quizSign||"")}&questionId=${encodeURIComponent(t)}`,r=Y`
    <div class="mb-4">
      <p class="lead" style="font-weight: 500;">
        You will interact with a real (testnet) blockchain. You must acquire funds and send a precise transaction to an exam vault.
      </p>

      <div class="card mb-4 border-primary shadow-sm">
        <div class="card-header bg-primary text-white">
          <h5 class="mb-0">Your Mission</h5>
        </div>
        <div class="card-body">
          <ol>
            <li><strong>Install Phantom:</strong> Install the Phantom Wallet extension.</li>
            <li><strong>Switch to Devnet:</strong> Open Phantom settings -> Developer Settings -> Enable Testnet mode -> Select Solana Devnet.</li>
            <li><strong>Fund Wallet:</strong> Use the "Request Airdrop" feature or a <a href="https://faucet.solana.com/" target="_blank" rel="noopener noreferrer">Devnet faucet</a> to get free SOL.</li>
            <li><strong>Execute Transaction:</strong> Execute a transaction to the target vault with the <strong>Exact Amount</strong> AND the <strong>Unique Memo Code</strong> assigned to you inside the portal. Note: You may need the <code>solana-cli</code> or **Solana Playground** to include a memo. You can even use solana web3.js.</li>
          </ol>
        </div>
      </div>

      <div class="ratio ratio-16x9 shadow rounded overflow-hidden mb-4" style="height: 300px; border: 1px solid #dee2e6;">
        <iframe
          id="crypto-portal"
          title="Crypto Transfer Reqs"
          src="${l}"
          style="background:#0b0f19;"
        ></iframe>
      </div>

      <div class="mb-4">
        <label for="${t}" class="form-label"><strong>Transaction Signature (TxID)</strong></label>
        <textarea
          class="form-control font-monospace"
          id="${t}"
          name="${t}"
          rows="2"
          spellcheck="false"
          placeholder="Paste your base58 Solana Devnet transaction signature here..."
        ></textarea>
        <div class="form-text mt-2 text-muted">
          Our backend will query the Solana Devnet to verify your transaction.
        </div>
      </div>
    </div>
  `;return{id:t,title:s,weight:a,question:r,answer:async n=>{let i=await fetch("/backendVerify",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({email:e.email,quizSign:e.quizSign,response:n?n.trim():null,weight:a,questionId:t})}),o=await i.json();if(!i.ok)throw new Error(o.error||"Unable to verify transaction.");return o}}}var k=p(()=>{"use strict"});var x={};g(x,{DAMAGED_QR_QUESTION_ID:()=>S,default:()=>U});import{html as N}from"https://cdn.jsdelivr.net/npm/lit-html@3/lit-html.js";async function U({user:e,weight:a=10}){let t=S,s="Damaged QR Forensics: Solana Devnet Trace",l=`./questionData?email=${encodeURIComponent(e.email)}&quizSign=${encodeURIComponent(e.quizSign||"")}&questionId=${encodeURIComponent(t)}`,r=N`
    <div class="mb-4">
      <p class="lead" style="font-weight: 500;">
        Repair a diagonally 50% damaged QR code, decode the hidden 7-character fragment, complete the masked Solana
        devnet signature, and use it to recover the transaction details.
      </p>

      <div class="card mb-4 border-primary shadow-sm">
        <div class="card-header bg-primary text-white">
          <h5 class="mb-0">Your Mission</h5>
        </div>
        <div class="card-body">
          <ol>
            <li><strong>Repair the QR:</strong> Reconstruct the top-left-diagonal damage from the portal below.</li>
            <li><strong>Scan the payload:</strong> The recovered message is the 7 missing characters inside the masked transaction signature.</li>
            <li><strong>Look up the transaction:</strong> Fill in the signature gap, then query Helius Devnet RPC.</li>
            <li><strong>Submit the facts:</strong> Provide only <code>from</code>, <code>to</code>, and <code>amount</code>.</li>
          </ol>
        </div>
      </div>

      <div class="ratio ratio-16x9 shadow rounded overflow-hidden mb-4" style="height: 720px; border: 1px solid #dee2e6;">
        <iframe
          id="damaged-qr-portal"
          title="Damaged QR Solana trace challenge"
          src="${l}"
          style="background:#f5efe6;"
        ></iframe>
      </div>

      <div class="mb-4">
        <label for="${t}" class="form-label"><strong>Submission Payload (JSON)</strong></label>
        <p class="form-text">
          Submit a JSON object with the recovered transaction details.
        </p>
        <pre class="bg-light p-2 rounded"><code>{
  "from": "Wallet Address",
  "to": "Wallet Address",
  "amount": "0.02301"
}</code></pre>
        <textarea
          class="form-control font-monospace"
          id="${t}"
          name="${t}"
          rows="10"
          spellcheck="false"
          placeholder='{
  "from": "...",
  "to": "...",
  "amount": "..."
}'
        ></textarea>
        <div class="form-text mt-2 text-muted">
          The backend verifies the assigned transaction and checks your <code>from</code>, <code>to</code>, and <code>amount</code> against Helius Devnet RPC.
        </div>
      </div>
    </div>
  `;return{id:t,title:s,weight:a,question:r,answer:async n=>{let i=await fetch("/backendVerify",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({email:e.email,quizSign:e.quizSign,response:n?n.trim():null,weight:a,questionId:t})}),o=await i.json();if(!i.ok)throw new Error(o.error||"Unable to verify submission.");return o}}}var S,q=p(()=>{"use strict";S="q-damaged-qr-crypto-server"});var I={};g(I,{default:()=>z});import{html as j}from"https://cdn.jsdelivr.net/npm/lit-html@3/lit-html.js";async function z({user:e,weight:a=10}){let t="q-discourse-analysis-server",s="Discourse Knowledge Base Analysis",l=`./questionData?email=${encodeURIComponent(e.email)}&quizSign=${encodeURIComponent(e.quizSign||"")}&questionId=${encodeURIComponent(t)}`,r=j`
    <div class="mb-3">
      <p class="lead">
        Analyse real data from the <strong>IIT Madras BS Degree Discourse forum</strong> by building
        a script that fetches, paginates, and aggregates posts across 14 course knowledge-base categories.
      </p>

      <div class="alert alert-primary">
        <h5>🎯 Why This Question Matters</h5>
        <p>
          This is one of the most <strong>industry-relevant</strong> tasks in the course. Every data
          science job involves extracting data from APIs, cleaning it, and computing statistics at scale.
          Here you do exactly that — on a real, live system. The skills you build here transfer directly
          to working with GitHub, Slack, Jira, Twitter, or any REST API you encounter professionally.
        </p>
        <ul class="mb-0">
          <li><strong>Real API, real data</strong> — the Discourse forum is a production system, not a toy dataset. You will encounter pagination, rate limits, and inconsistent fields.</li>
          <li><strong>Automation is the only path</strong> — 50 questions across 14 categories makes manual browsing impractical. You must write a script. This is the point.</li>
          <li><strong>Full pipeline practice</strong> — Fetch → paginate → parse JSON → filter by date/tag → aggregate (count, sum, argmax). Each step is a transferable skill.</li>
          <li><strong>Partial marks reward effort</strong> — every correct answer earns marks independently. A partially working scraper still scores. Start simple and iterate.</li>
          <li><strong>Frozen answers, reproducible results</strong> — all answers are based on a snapshot taken on 2026-04-25. Your script must produce deterministic output — exactly what production pipelines require.</li>
        </ul>
      </div>

      <div class="alert alert-success">
        <h5>✅ Recommended Approach: Discourse JSON API</h5>
        <p>
          <strong>Do not manually browse the forum.</strong> Use the Discourse JSON API — it is public,
          well-documented, and returns clean structured data. Here is the recommended pipeline:
        </p>
        <ol>
          <li>
            <strong>Fetch solved topics per category</strong> — paginate through all pages until empty:
            <br><code>GET /filter.json?q=category:&lt;cat&gt;+status:solved&amp;page=0</code>
            <br><code>GET /filter.json?q=category:&lt;cat&gt;+status:solved&amp;page=1</code> … and so on.
          </li>
          <li>
            <strong>Fetch full post data per topic</strong> — includes likes, usernames, accepted-answer flag:
            <br><code>GET /t/&lt;topic_id&gt;.json?page=1</code>
            <br>Paginate through post pages until the response has no more posts.
          </li>
          <li>
            <strong>Filter by date</strong> — use the <code>created_at</code> field on each post/topic.
          </li>
          <li>
            <strong>Aggregate</strong> — count, sum likes, find argmax username, etc. depending on the question type.
          </li>
          <li>
            <strong>Handle rate limits</strong> — add a small delay (e.g. <code>time.sleep(1)</code>) between requests to avoid being throttled.
          </li>
        </ol>
        <p class="mb-0">
          💡 <strong>Tip:</strong> The <code>actions_summary</code> field in each post contains like counts
          (action id = 2), and the <code>accepted_answer</code> boolean field marks the accepted reply.
          A reliable approach is: fetch all solved topics for one category, save every topic JSON locally,
          build a small script that computes reusable per-topic facts first (reply count, accepted post ID,
          latest reply ID, topic date, tags), and then answer all matching questions from that cached data
          instead of solving each prompt separately.
        </p>
      </div>

      <div class="alert alert-warning">
        <h5>📋 About Your 50 Tasks</h5>
        <p>
          You are assigned <strong>50 unique questions</strong> spanning all 14 course KB categories.
          Questions ask for exact statistics — total likes, top contributor username, post IDs, reply counts,
          or topic counts — for a specific category and time window.
          <strong>Answers must match exactly</strong> (usernames are case-insensitive; counts must be exact integers,
          and some count-style questions may require a compound answer format such as
          <code>7-184532</code> when explicitly requested in the prompt).
          All data is from <strong>solved topics only</strong>, scraped with <code>status:solved</code>.
        </p>
        <p class="mb-0">
          <strong>All answers are frozen as of 2026-04-25.</strong>
        </p>
      </div>

      <div class="alert alert-danger">
        <h5>⚠️ Important Note</h5>
        <p>
          You may <strong>not have access to every Discourse course category</strong> needed for your
          50 assigned tasks.
        </p>
        <p class="mb-0">
          If that happens, you will need to <strong>collaborate with peers who do have access</strong>
          to those courses and combine your findings to answer the full set of questions.
        </p>
      </div>

      <iframe
        title="Your 50 assigned tasks"
        src="${l}"
        style="width:100%;height:700px;border:1px solid #dee2e6;border-radius:12px;background:#fff;margin-bottom:1.5rem;"
      ></iframe>

      <div class="mb-4">
        <label for="${t}" class="form-label"><strong>Submission Payload (JSON)</strong></label>
        <p class="form-text">
          Submit a JSON object with keys <code>task1</code> through <code>task50</code>. String answers
          (usernames, post IDs, or compound identifiers) must be exact. Numeric answers (counts, like totals)
          must be exact integers unless the question explicitly asks for a compound format.
        </p>
        <pre class="bg-light p-2 rounded"><code>{
  "task1": "847",
  "task2": "s.anand",
  "task3": "7-184532",
  ...
  "task50": "7484"
}</code></pre>
        <textarea
          class="form-control font-monospace"
          id="${t}"
          name="${t}"
          rows="18"
          spellcheck="false"
          placeholder='{
  "task1": "...",
  "task2": "...",
  "task3": "...",
  ...
  "task50": "..."
}'
        ></textarea>
        <div class="form-text mt-2">
          Each correct answer earns partial marks. Your final score is proportional to the number of
          tasks you answer correctly out of 50.
        </div>
      </div>
    </div>
  `;return{id:t,title:s,weight:a,question:r,answer:async n=>{let i;try{i=JSON.parse(n)}catch{throw new Error("Your submission must be a valid JSON object.")}let o=await fetch("/backendVerify",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({email:e.email,quizSign:e.quizSign,response:i,weight:a,questionId:t})}),d=await o.json();if(!o.ok)throw new Error(d.error||"Unable to verify answers.");return d}}}var $=p(()=>{"use strict"});import{html as u,render as D}from"https://cdn.jsdelivr.net/npm/lit-html@3/lit-html.js";function h(e,a){let t=u`<ol class="mt-3">
    ${e.map(({id:r,title:c,weight:n})=>u`<li><a href="#h${r}">${c}</a> (${n} ${n==1?"mark":"marks"})</li>`)}
  </ol>`,s=[u`<h1 class="display-6">Questions</h1>`,t,...e.map(({id:r,title:c,weight:n,question:i,help:o},d)=>(o&&!Array.isArray(o)&&(o=[o]),u`
        <div class="card my-5" data-question="${r}" id="h${r}">
          <div class="card-header">
            <span class="badge text-bg-primary me-2">${d+1}</span>
            ${c} (${n} ${n==1?"mark":"marks"})
          </div>
          ${o?o.map(T=>u`<div class="card-body border-bottom">${T}</div>`):""}
          <div class="card-body">${i}</div>
          <div class="card-footer d-flex">
            <button type="button" class="btn btn-primary check-answer" data-question="${r}">Check</button>
          </div>
        </div>
      `))],l={index:t,questions:s};for(let[r,c]of a)D(l[c],r)}import{unsafeHTML as P}from"https://cdn.jsdelivr.net/npm/lit-html@3/directives/unsafe-html.js";import{Marked as O}from"https://cdn.jsdelivr.net/npm/marked@13/+esm";var f="https://tds.s-anand.net",y=e=>e&&!e.match(/^(https?|mailto):/),R=new O({renderer:{image(e,a,t){return y(e)&&(e=`${f}/${e}`),`<img src="${e}" alt="${t}" ${a?`title="${a}"`:""} class="img-fluid" loading="lazy">`},link(e,a,t){return y(e)&&(e=`${f}/${e.endsWith(".md")?`#/${e.replace(/\.md$/,"")}`:e}`),`<a href="${e}" ${a?`title="${a}"`:""} target="_blank">${t}</a>`}}}),m=e=>P(R.parse(e));async function Z(e,a){let t=[{...await Promise.resolve().then(()=>(w(),b)).then(s=>s.default({user:e,weight:12})),help:[m(`
### Ask AI

- [How do I use Python to scrape a .onion website that requires JavaScript rendering?](#askai)
- [What are the best practices for scraping data from websites using Python?](#askai)
- [How do I protect myself when accessing dark web sites?](#askai)
`)]},{...await Promise.resolve().then(()=>(k(),v)).then(s=>s.default({user:e,weight:3})),help:[m(`
### Ask AI

- [How do I use the Phantom Wallet to interact with Solana Devnet?](#askai)
- [What is the difference between SOL and Lamports?](#askai)
- [How do you look up a transaction signature on a blockchain explorer?](#askai)
- [How do I use solana web3.js to send a transaction with a memo?](#askai)
- [What is the difference between Solana Devnet, Testnet, and Mainnet?](#askai)
`)]},{...await Promise.resolve().then(()=>(q(),x)).then(s=>s.default({user:e,weight:3})),help:[m(`
### Ask AI

- [How can I repair a diagonally damaged QR code and make it scannable again?](#askai)
- [How do I scan or decode a QR code from an SVG file using Python or JavaScript?](#askai)
- [How do I search a list of Solana signatures for a recovered substring?](#askai)
- [How do I call Helius or Solana JSON-RPC getTransaction for a devnet signature?](#askai)
- [How do I extract sender, receiver, and amount from a jsonParsed Solana transaction?](#askai)
`)]},{...await Promise.resolve().then(()=>($(),I)).then(s=>s.default({user:e,weight:12})),help:[m(`
### Ask AI

- [How do I use the Discourse API to fetch topic lists and paginate through results?](#askai)
- [How do I extract post-level data (likes, reply counts, accepted answers) from the Discourse JSON API?](#askai)
- [How do I write a Python script to aggregate statistics from Discourse API responses?](#askai)
- [How can I filter Discourse topics by category, tag, and date range using the API?](#askai)
- [How do I find the accepted answer post in a Discourse topic using the API?](#askai)
`)]}];return h(t,a),Object.fromEntries(t.map(({id:s,...l})=>[s,l]))}export{Z as questions};
