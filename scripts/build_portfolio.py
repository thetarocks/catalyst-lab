from pathlib import Path
import json,html,re,hashlib,shutil
r=Path(__file__).resolve().parents[1];site=r/'site'
# The standalone honors page is maintained verbatim, outside the portfolio templates.
honors_page = site / 'honors/index.html'
honors_original = honors_page.read_bytes()
(site/'assets/illustrations').mkdir(exist_ok=True)
(site/'assets/allocation').mkdir(exist_ok=True)
for name in ['model.mjs','fixtures.mjs','suite.mjs','suite.css']:
 shutil.copy2(r/'allocation'/name,site/'assets/allocation'/name)
for asset in (r/'experiments/assets').glob('*.svg'):
 shutil.copy2(asset,site/'assets/illustrations'/asset.name)
lab='https://lab.yourcatalyst.in';repo='https://github.com/thetarocks/catalyst-lab'
static=json.loads((site/'evidence/josaa-static.json').read_text());dynamic=json.loads((site/'evidence/josaa-dynamic.json').read_text())
ink='#172b24';lime='#d7ff3f'
def chip(text,url):
 code = text in {'Engine source','Sybil follow-on source','Matching engine','Model source'}
 icon = '<svg width="16" height="16" viewBox="0 0 24 20" aria-hidden="true"><path d="M8 4L2 10L8 16M16 4L22 10L16 16M14 2L10 18" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>' if code else ''
 label = 'GitHub · '+text if code else text
 return f'<a class="artifact-chip{" code-chip" if code else ""}" href="{url}">{icon}{label} ↗</a>'
def grounding(items):
 return '<div class="grounding"><h4>Grounding &amp; checks</h4><ul>'+''.join('<li>'+item+'</li>' for item in items)+'</ul></div>'
def underhood(body):
 return '<details class="underhood"><summary>Under the hood · architecture &amp; edge cases</summary><div class="underhood-body">'+body+'</div></details>'
runtime=json.loads((r/'evidence/runtime.json').read_text())
for name in ['runtime.json','arbitrum-proposals.json']:
 (site/'evidence'/name).write_bytes((r/'evidence'/name).read_bytes())
manifest=json.loads((r/'evidence/arbitrum-proposals.json').read_text())
manifest_summary={'source_url':'https://github.com/thetarocks/arbitrum-quadratic-voting-simulation/blob/main/proposals_manifest.json','source_sha256':hashlib.sha256((r/'evidence/arbitrum-proposals.json').read_bytes()).hexdigest(),'proposals':len(manifest),'reported_vote_count_total':sum(x['votes'] for x in manifest),'proposal_score_min':min(x['scores_total'] for x in manifest),'proposal_score_max':max(x['scores_total'] for x in manifest),'scope':'Proposal metadata, not an independent ballot-level replication. Vote counts and scores can include the same participants across proposals; scores are not dollars or unique token holdings.'}
(site/'evidence/arbitrum-manifest-summary.json').write_text(json.dumps(manifest_summary,indent=2)+'\n')
da_ground=grounding(['<strong>Target:</strong> university-admissions allocation: 60 applicants / 17 programs in the static audit, 80 applicants in the dynamic audit. Synthetic preferences; no documented official source/year for the sample cutoff table.','<strong>Check:</strong> 50 paired trials concern one selected applicant and four possible upstream withdrawal sets, repeatedly sampled. Each pair shares the same withdrawal; trial-level matches are published.',f'<strong>Measured locally:</strong> {runtime["workloads"]["static"]["assignment_runs"]:,} matching runs in {runtime["workloads"]["static"]["median_ms"]/1000:.2f} s median; five timed samples after warm-up, Python {runtime["environment"]["python"]}, macOS ARM64. <a href="evidence/runtime.json">Timing record ↗</a>'])
da_hood=underhood(f'<ol class="architecture-flow"><li>Sample ranks → synthetic preferences</li><li>DA kernel → round actions → paired withdrawals</li><li>Assignment ledger → assertions → versioned JSON</li></ol><h4>What broke during development</h4><p>A later, higher-priority applicant could win a seat in the program list while their own <code>current_match</code> stayed empty. The repair updates both sides of the assignment.</p><pre><code>assert allocation["P"] == ["higher"]\nassert higher.current_match == "P"\nassert lower.current_match is None</code></pre><p><a href="{repo}/blob/main/tests/test_da.py">Read the displacement regression ↗</a></p><p><strong>Performance boundary:</strong> program-side sorting and a list queue make this an inspectable small-market implementation. The timing is for this synthetic workload, not a national-scale or browser benchmark.</p>')
dao_ground=grounding([f'<strong>Archived grounding:</strong> {manifest_summary["proposals"]} proposal records report {manifest_summary["reported_vote_count_total"]:,} votes in total; this is not a count of unique voters.',f'<strong>Voting-power scale:</strong> {manifest_summary["proposal_score_min"]/1e6:.1f}m–{manifest_summary["proposal_score_max"]/1e6:.1f}m recorded Snapshot score per proposal. Scores are not dollars or unique token holdings.','<strong>Inspect:</strong> <a href="evidence/arbitrum-proposals.json">proposal IDs and metadata</a> · <a href="evidence/arbitrum-manifest-summary.json">aggregation and provenance</a>. Metadata totals differ from the paper’s processed ballot count.'])
dao_hood=underhood(f'<ol class="architecture-flow"><li>Snapshot GraphQL → paginated vote collection</li><li>Choice mapping → linear / square-root tallies</li><li>Reconstruction checks → outcome comparison</li></ol><h4>An edge case that changes the conclusion</h4><p>At nine equal wallets and an opposing gap of 2W, the added weight is exactly 2W: a tie. A strict reversal first occurs at ten wallets. The implementation checks both the boundary and the integer immediately below it.</p><p><code>(√k − 1)W &gt; G</code></p><p><a href="{repo}/blob/main/tests/test_benchmark_evidence.py">Read the strict-boundary checks ↗</a>. December ballot recovery gives minimum equal-split counts of 4, 7, 230 and 895 identities. Grants remains provisional. These are analytical thresholds from summaries, not observed exploits. The collector still needs robust handling of equal-timestamp page boundaries. Complete raw ballots are not archived here; this preview checks the analytical calculation, not an observed attack.</p>')
finance_ground=grounding(['<strong>Real friction:</strong> a displayed quote covers limited liquidity. The model exposes the fills behind the average execution price.','<strong>Checks:</strong> price priority, FIFO at the same price, partial fills and book exhaustion each have explicit tests.','<strong>Reproduce:</strong> seed 42 and the full input set are carried into the simulator link and numerical exports.'])
finance_hood=underhood(f'<ol class="architecture-flow"><li>Seed + controls → synthetic resting orders</li><li>Price/time sort → fills → remaining quantity</li><li>Shared model output → SVG, explanation and export</li></ol><h4>When liquidity runs out</h4><p>An unfilled market order must not invent a fill or become a resting limit order. The fill ledger preserves the unexecuted remainder; try a 4,000-share order in the preview.</p><p><a href="{repo}/blob/main/experiments/models.test.mjs">Read the exhaustion and FIFO tests ↗</a>. This implementation sorts an array and removes filled orders from its front; a production exchange would need different data structures and execution constraints.</p>')

def takeaway(label,text):return f'<div class="takeaway"><span>{label}</span><p>{text}</p></div>'
mini_da='''<div class="mini-lab da-preview"><div class="mini-label">COUNTERFACTUAL PREVIEW / TWO APPLICANTS</div><h3>A vacancy. Two decisions.</h3><div class="choice-buttons" role="group" aria-label="Candidate action"><button type="button" data-action="FLOAT" aria-pressed="true">Float</button><button type="button" data-action="FREEZE" aria-pressed="false">Freeze</button></div><svg id="da-diagram" viewBox="0 0 550 210" role="img" aria-label="Two-round allocation illustration"></svg><label for="da-stage">Move through the rounds <output id="da-stage-value"></output></label><input id="da-stage" type="range" min="0" max="2" step="1" value="0"><p id="da-insight" role="status"></p><small>Illustrative two-seat example. The linked audit uses larger synthetic cohorts.</small></div>'''
mini_sybil='''<div class="mini-lab sybil-preview"><div class="mini-label">IDENTITY SPLITTING / FIXED TOKEN BUDGET</div><h3>One balance. Many voices.</h3><div class="scenario-presets" role="group" aria-label="Sybil illustration presets"><button type="button" data-sybil-k="9" data-sybil-gap="2">9 wallets · tie</button><button type="button" data-sybil-k="16" data-sybil-gap="2">16 wallets · reversal</button><button type="button" data-sybil-k="9" data-sybil-gap="4">Wider lead · no reversal</button></div><svg id="sybil-diagram" viewBox="0 0 550 210" role="img" aria-label="Square-root voting weight as wallet count increases"></svg><label for="sybil-k">Wallets sharing the same budget <output id="sybil-k-value"></output></label><input id="sybil-k" type="range" min="1" max="64" step="1" value="9"><label for="sybil-gap">Opposing lead / initial attacker weight <output id="sybil-gap-value"></output></label><input id="sybil-gap" type="range" min="0" max="8" step="0.1" value="2"><p id="sybil-insight" role="status"></p><small>Equal splits, no identity cost and fixed opposing tally. Analytical illustration, not an observed attack.</small></div>'''
research=f'''<section id="research" class="research-section"><p class="research-eyebrow">FEATURED AUDITS / READ THE RESULT, THEN INSPECT IT</p><h2>Who gets a seat?<br><em>Who gets a say?</em></h2><p class="research-lede">Two projects about allocation and influence. The findings below are bounded by the data and assumptions behind them.</p><div class="research-grid"><article class="research-card"><div class="research-card-copy"><p class="research-eyebrow">01 / ALLOCATION MECHANISMS</p><h3>JoSAA allocation audit</h3>{takeaway('KEY MODEL RESULT',f'Early Freeze cost the selected applicant one preference tier in {dynamic["trials_with_missed_upgrade"]}/{dynamic["paired_trials"]} paired trials.')}<p class="research-scope"><strong>Data &amp; limitations</strong> · Single-round applicant DSIC is established theory. This project studies implementation and multi-round decisions using synthetic preferences.</p><p class="stack-line"><strong>Stack</strong> Python standard library · pytest · JavaScript ES modules · SVG · GitHub Pages</p>{da_ground}{da_hood}<p class="design-implication"><strong>Interface hypothesis:</strong> preview which upgrades Freeze rules out before asking an applicant to commit. This requires user testing; it is not a validated policy recommendation.</p><div class="invariant-suite"></div><div class="artifact-links">{chip('Interactive sandbox',lab+'/')}{chip('Engine source',repo+'/tree/main/core')}{chip('Technical note PDF','artifacts/josaa-technical-note.pdf')}{chip('Benchmark JSON','evidence/josaa-dynamic.json')}{chip('Tests & CI',repo+'/actions/workflows/validate.yml')}</div></div>{mini_da}</article><article class="research-card"><div class="research-card-copy"><p class="research-eyebrow">02 / SSRN WORKING PAPER &amp; COMPUTATIONAL PIPELINE</p><h3>Arbitrum governance counterfactuals</h3>{takeaway('HEADLINE RESULT / SSRN PREPRINT','Square-root reweighting changed the winning choice in 4 of 15 sampled Arbitrum proposals (26.7%).')}<p class="research-scope"><strong>Data &amp; limitations</strong> · Reported in the SSRN preprint; selected high-turnout proposals, not all DAO decisions. Reweighting holds observed votes fixed. The Sybil preview below is a separate analytical model.</p><p class="stack-line"><strong>Stack</strong> Python · NumPy · pandas · Matplotlib · requests · Snapshot GraphQL</p><p class="scale-line"><strong>Scope</strong> Paper: ~850,000 Snapshot vote records / 15 proposals. Repo includes pagination and reconstruction checks; complete raw ballots are not archived.</p>{dao_ground}{dao_hood}<div class="artifact-links">{chip('SSRN preprint','https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7103878')}{chip('Sybil follow-on source','https://github.com/thetarocks/dao-sybil-resilience')}{chip('Collection pipeline','https://github.com/thetarocks/arbitrum-quadratic-voting-simulation')}{chip('Technical note PDF','artifacts/sybil-technical-note.pdf')}{chip('Boundary evidence','evidence/sybil-boundaries.json')}{chip('Boundary checks',repo+'/blob/main/tests/test_benchmark_evidence.py')}</div></div>{mini_sybil}</article></div></section>'''
finance=f'''<article class="research-card finance-feature"><div class="research-card-copy"><p class="research-eyebrow">03 / FINANCE &amp; ECONOMICS NOTEBOOK</p><h3>From the quote<br>to the actual fill.</h3>{takeaway('HEADLINE MODEL RESULT / SEED 42','A 1,200-share sweep consumes ten price levels and pays 52.808 bps against the $100 midpoint in the default book.')}<p class="research-scope"><strong>Data &amp; limitations</strong> · Synthetic, static single-venue order book. No cancellations, hidden orders, exchange fees or latency.</p><p class="stack-line"><strong>Stack</strong> JavaScript ES modules · SVG · node:test · GitHub Actions / Pages</p><p class="scale-line"><strong>Collection</strong> Six models, including market microstructure, AMMs, hedging, portfolio tails, bank networks and auctions.</p>{finance_ground}{finance_hood}<div class="artifact-links">{chip('Open all six models',lab+'/experiments/')}{chip('Maths & code guide',lab+'/experiments/learn.html')}{chip('Matching engine',repo+'/blob/main/experiments/models.mjs')}{chip('Numerical evidence','evidence/experiment-results.json')}</div></div><div class="mini-lab landing-market-preview" aria-label="Live market execution preview"></div></article>'''
# Only two flagship projects; the established finance models form one teaching collection.
start=research.index('<article class="research-card">'); end=research.index('</article>',start)+len('</article>')
da_card=research[start:end].replace('01 / ALLOCATION','02 / ALLOCATION')
second_start=end; second_end=research.index('</article>',second_start)+len('</article>')
dao_card=research[second_start:second_end].replace('02 / SSRN','01 / SSRN')
da_card=da_card.replace('<h3>JoSAA allocation audit</h3>','<h3>JoSAA allocation audit</h3><p class="ownership-note"><strong>Sharvina’s work:</strong> framed the counselling-fairness question and developed the original matching, quota and multi-round audit project. <a href="/aboutme/#contributions">Contribution record ↗</a></p>')
dao_card=dao_card.replace('<h3>Arbitrum governance counterfactuals</h3>','<h3>Arbitrum governance counterfactuals</h3><p class="ownership-note"><strong>Sharvina’s work:</strong> researched and wrote the SSRN preprint and pursued the subsequent Sybil study. <a href="https://github.com/thetarocks/arbitrum-quadratic-voting-simulation">Original pipeline ↗</a> · <a href="/aboutme/#contributions">Contribution record ↗</a></p>')
research=research[:start]+dao_card+da_card+research[second_end:]
research=research.replace('FEATURED AUDITS / READ THE RESULT, THEN INSPECT IT','TWO FLAGSHIP PROJECTS / GOVERNANCE + ALLOCATION')
finance='<section id="computational-lab" class="research-section"><p class="research-eyebrow">ONE COMPUTATIONAL LABORATORY / SIX ESTABLISHED MODELS</p><h2>Learn the mechanism.<br><em>Then stress-test it.</em></h2><p class="research-lede">An educational companion to the two research projects: six implementations of established finance and economics models, with synthetic inputs, seeded runs and shared numerical checks. These are not six original research papers.</p>'+finance.replace('03 / FINANCE &amp; ECONOMICS NOTEBOOK','LAB PREVIEW / MARKET MICROSTRUCTURE')+'</section>'
ssrn='https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7103878'
overview=f'''<section class="quick-path" id="overview" aria-labelledby="overview-title"><div class="quick-header"><p class="research-eyebrow">SHARVINA / THE 60-SECOND PATH</p><h2 id="overview-title">Two questions.<br><em>Evidence you can open.</em></h2><p>I study how rules distribute access and influence, from DAO votes to India’s admissions counselling.</p></div><div class="quick-results"><article><span>01 / DAO GOVERNANCE</span><h3>4 of 15 outcomes changed.</h3><p>The preprint reweights observed votes by square root. It holds behaviour fixed; it does not predict what voters would do under new rules.</p><a href="{ssrn}">Read the original SSRN preprint ↗</a></article><article><span>02 / MULTI-ROUND ALLOCATION</span><h3>One tier lost in 50/50 paired trials.</h3><p>Early Freeze forfeited an upgrade for one selected synthetic applicant. Repeated withdrawal scenarios make this a conditional finding, not a student-wide regret rate.</p><a href="evidence/josaa-dynamic.json">Inspect every paired result ↗</a></article><article><span>ONE ENGINEERING CHALLENGE</span><h3>A seat assigned. A match missing.</h3><p>A displacement could update a program’s list without updating the winner’s own state. A regression test now checks both records and the displaced applicant.</p><a href="{repo}/blob/main/tests/test_da.py">Open the regression test ↗</a></article></div><nav class="quick-nav" aria-label="Portfolio reading path"><a href="#research">Explore the two projects ↓</a><a href="/aboutme/#contributions">Who did what ↗</a><a href="#validation">Review &amp; limitations ↓</a><a href="#computational-lab">Six-model teaching lab ↓</a></nav></section>'''
validation=f'''<section class="evidence-ledger architecture-section" id="validation"><p class="research-eyebrow">RESEARCH DEVELOPMENT / WHAT CHANGED + WHAT IS VERIFIED</p><h2>The objections<br><em>became the next question.</em></h2><div class="architecture-grid"><article><span>DAO / START → CHALLENGE → FOLLOW-UP</span><h3>Reweighting is only the start.</h3><p>Sharvina’s initial line of inquiry was quadratic voting. The preprint compared outcomes with observed votes held fixed. In editorial feedback on a rejected submission, an editor questioned the novelty of changed outcomes and noted that capital concentration could respond to new voting rules.</p><p>That objection prompted the Sybil follow-up: what happens when one balance is split among identities? The equal-split model isolates one response; it still does not model endogenous concentration or actual voter behaviour.</p><a href="https://github.com/thetarocks/dao-sybil-resilience">Follow the analytical extension ↗</a></article><article><span>JoSAA / MOTIVATION → MODEL → BOUNDARY</span><h3>Fair in which round?</h3><p>Living in India amid the JEE admissions race made Sharvina curious about counselling fairness. The project connects matching theory to explicit quota rules and Freeze, Float and Slide decisions.</p><p>The distinction that matters: single-round DSIC is established theory; it does not settle the consequences of an irreversible action when later vacancies appear. The synthetic audit explores that narrower question, without claiming to validate official JoSAA outcomes.</p><a href="artifacts/josaa-technical-note.pdf">Read method, results &amp; limitations ↗</a></article><article><span>VALIDATION / EVIDENCE STATUS</span><h3>Preprint ≠ peer review.</h3><p><strong>Public:</strong> SSRN working paper, source histories, benchmark JSON and automated checks. The hosted technical notes are project documentation.</p><p><strong>Author-reported:</strong> editorial feedback and rejection, paraphrased here from private correspondence. The correspondence is not published for independent verification; the feedback is not an endorsement.</p><p>No independently verified user study, external replication or peer-reviewed acceptance is presented. Internal tests support reproducibility, not external validation.</p><a href="{repo}/actions/workflows/validate.yml">Inspect internal CI ↗</a></article></div></section>'''
contributions=f'''<section class="architecture-section" id="contributions"><p class="research-eyebrow">RESEARCH &amp; DEVELOPMENT RECORD</p><h2>My questions.<br><em>A visible development record.</em></h2><div class="architecture-grid"><article><h3>Research by Sharvina</h3><p>I researched and wrote the DAO preprint and pursued the Sybil follow-up after editorial criticism. For JoSAA, I developed the original matching and multi-round audit project to explore counselling fairness. The original repository history records the engine, quota, data and audit work.</p><a href="{repo}/commits/main/">JoSAA development history ↗</a></article><article><h3>Computational tools</h3><p>The portfolio includes six educational finance models, an allocation teaching interface, an invariant inspector and reproducible benchmark records. The code links show the kernels, numerical checks and implementation changes behind each result.</p></article><article><h3>Analysis &amp; writing boundaries</h3><p>The SSRN preprint is my research writing. The maths/code guide and technical notes explain the models, checks and interpretation. Published audit results are tied to inspectable code and synthetic inputs; they are empirical checks within stated assumptions, not new mathematical proofs.</p><a href="{repo}/blob/main/docs/contributions.md">Full source and contribution map ↗</a></article></div></section>'''

architecture=f'''<section class="architecture-section" id="architecture"><div><p class="research-eyebrow">WHAT RUNS WHERE</p><h2>A small stack.<br><em>Visible evidence.</em></h2></div><div class="architecture-grid"><div><span>01 / OFFLINE AUDITS</span><h3>Python kernels</h3><p>Explicit applicant state, matching, counterfactual trials and versioned JSON. Source hashes record the exact inputs behind the published benchmark.</p></div><div><span>02 / INTERACTIVE LAB</span><h3>Browser computation</h3><p>JavaScript ES modules, seeded simulation, SVG charts and CSV/JSON exports. Models run locally; an application server is not needed.</p></div><div><span>03 / DELIVERY & CHECKS</span><h3>GitHub Pages + Actions</h3><p>Static HTML/CSS/JavaScript, deployed from a public repository. CI checks numerical identities and presentation behavior; a passing suite is not a claim of complete test coverage.</p></div></div><a class="ci-badge" href="{repo}/actions/workflows/validate.yml"><img src="{repo}/actions/workflows/validate.yml/badge.svg" alt="Live GitHub Actions validation status" width="145" height="20"></a><div class="artifact-links">{chip('Architecture & reproduction',repo+'/blob/main/README.md')}{chip('Published source','https://github.com/thetarocks/yourcatalyst-site')}</div></section>'''
# Add precise, default-scenario takeaways to each of the six existing model cards.
findings={
'orderbook':('1,200 shares consume ten price levels: VWAP $100.528 and 52.808 bps cost against the $100 midpoint.','40 resting orders · price/time matching · fill ledger'),
'amm':('A 1,000 A swap against 5,000 A reserves receives 83,124.896 B after a 0.3% fee. Separately, a doubled external price implies −5.719% LP return relative to holding, before fees.','Closed-form reserve accounting · two sampled curves'),
'hedge':('Even with matched 20% pricing/path volatility, discrete hedging produces $0.934 sample P&L dispersion across 600 paths at weekly rebalancing and 2 bps costs.','600 seeded GBM paths · 52 intervals · self-financing ledger'),
'risk':('Holding analytic volatility at 11.857%, switching Gaussian shocks to standardized t₅ changes worst-5% mean loss from 17.704% to 19.742% in the seeded example.','12,000 return draws · 1,326 grid portfolios · covariance-preserving sampling'),
'contagion':('In the default eight-bank ring, a 100-unit loss at Bank 1 produces three secondary defaults and 55.702 units of outside-creditor losses.','8 banks + outside creditor · iterative pro-rata clearing'),
'auctions':('With five bidders and no reserve, both formats have $66.67 theoretical expected revenue. The 10,000 paired draws estimate $66.776 versus $66.713.','10,000 paired value draws · reserve-aware first-price bids')}
limits={'orderbook':'Static synthetic book; no cancellations, hidden liquidity or latency.','amm':'Two-token constant-product model; no arbitrage path, MEV or fee-income forecast.','hedge':'GBM paths and discrete rebalancing; no volatility surface, jumps or real execution.','risk':'Synthetic stationary returns; tail estimates depend on the assumed distribution.','contagion':'Stylized fixed liabilities and pro-rata clearing; no liquidity runs or fire sales.','auctions':'Independent uniform private values and risk-neutral bidders; no collusion or entry costs.'}
checks={
'orderbook':('Price–time priority, partial fills and exhausted liquidity.','FIFO and no-invented-liquidity assertions.',159),
'amm':('A swap changes reserves; fees alter the invariant.','Zero-fee identity, fee growth and doubled-price divergence.',50),
'hedge':('More rebalancing also means more transaction costs.','Paired cost/no-cost paths and a self-financing cash ledger.',283),
'risk':('The same covariance can hide very different tail losses.','Covariance construction, weight sums and seeded tail comparisons.',400),
'contagion':('A creditor’s asset is another bank’s liability.','Hand-solved chain, limited liability and clearing residual.',574),
'auctions':('Revenue equivalence depends on bidders and payment rules.','Shared value draws and analytic no-reserve revenue.',668)}
def enrich(raw):
 for model,(finding,scale) in findings.items():
  # Insert after each project question, before the expandable method notes.
  pattern=r'(<article[^>]*>.*?href="https://lab\.yourcatalyst\.in/experiments/#'+model+r'".*?)(<details\s)'
  friction,check,line=checks[model]
  validation=grounding(['<strong>Real friction:</strong> '+friction,'<strong>Validation:</strong> '+check])+chip('Model source',repo+f'/blob/main/experiments/models.mjs#L{line}')
  extra=takeaway('SEEDED MODEL EXAMPLE / SEED 42',finding)+validation+f'<p class="research-scope"><strong>Limitations</strong> · {limits[model]}</p>'+f'<p class="stack-line"><strong>Stack</strong> JavaScript ES modules · SVG · node:test · GitHub Pages</p><p class="scale-line"><strong>Computation</strong> {scale}</p><p class="evidence-link"><a href="evidence/experiment-results.json">Exact parameters &amp; outputs ↗</a></p>'
  raw=re.sub(pattern,lambda m:m.group(1)+extra+m.group(2),raw,count=1,flags=re.S)
 return raw

def portfolio_header(prefix, current):
 links = [
  ('Projects', prefix+'projects/'),
  ('Finance notebook', lab+'/experiments/'),
  ('Organic Reaction Atlas', 'https://thetarocks.github.io/organic-reaction-atlas/'),
  ('About me', prefix+'aboutme/'),
  ('GitHub ↗', 'https://github.com/thetarocks'),
 ]
 items = []
 for label, href in links:
  active = ' aria-current="page"' if current == label else ''
  items.append(f'<a href="{href}"{active}>{label}</a>')
 home = ' aria-current="page"' if current == 'Home' else ''
 return f'''<header class="site-header">
  <a class="site-wordmark" href="{prefix}"{home}><span class="site-mark" aria-hidden="true">✳</span> Your Catalyst</a>
  <nav class="site-nav" aria-label="Main navigation">{"".join(items)}</nav>
  <button class="theme-toggle" type="button" aria-pressed="false" hidden><span class="theme-icon" aria-hidden="true"></span> Dark mode</button>
 </header>'''

def project_theme(raw):
 raw=re.sub(r'^\s*<div[^>]*>', '<div class="site-projects">', raw, count=1)
 raw=re.sub(r'(<section)(\s+style="\s*)background: #172b24;', r'\1 class="site-hero projects-hero"\2background: var(--hero-background);', raw, count=1)
 raw=raw.replace('<article class="research-card">','<article class="research-card governance-card">',1)
 raw=raw.replace('<article class="research-card">','<article class="research-card allocation-card">',1)
 raw=raw.replace('<article style="flex: 1 1 400px; min-width: 0; margin-bottom: 25px">','<article class="experiment-card">')
 raw=re.sub(r'background: #d7ff3f;(\s*)color: #172b24',r'background: var(--yellow);\1color: var(--fixed-ink)',raw)
 for before, after in (
  ('background: #172b24', 'background: var(--ink-panel)'),
  ('#172b24', 'var(--ink)'), ('#f4f1e9', 'var(--on-panel)'),
  ('#d7ff3f', 'var(--yellow)'), ('#536158', 'var(--muted)'),
  ('#c3cdbc', 'var(--panel-muted)'), ('#bbc9b2', 'var(--panel-muted)'),
  ('#ced2c4', 'var(--line)'),
 ):
  raw=raw.replace(before,after)
 return raw

def wrap(raw, title, depth=0):
 assets=site/'assets'
 version=hashlib.sha256(b''.join((assets/name).read_bytes() for name in ('site.mjs','site.css','theme.js'))).hexdigest()[:10]
 prefix='../'*depth or './'
 current=title if depth else 'Home'
 raw=raw.replace('<!-- wp:html -->','').replace('<!-- /wp:html -->','')
 raw=re.sub(r'<header\b[^>]*>.*?</header>|<footer\b[^>]*>.*?</footer>', '', raw, flags=re.S)
 if current=='Projects':
  raw=project_theme(raw)
 identity=f'<p class="identity-strip">Projects by <a href="{prefix}aboutme/">Sharvina</a> · Algorithms, markets &amp; governance</p>'
 raw=re.sub(r'<div class="(?:compact-home|site-projects|site-about)">',lambda m: m[0]+identity,raw,count=1)
 raw=raw.replace('src="https://lab.yourcatalyst.in/experiments/assets/',f'src="{prefix}assets/illustrations/')
 raw=re.sub(r'href="/(projects|aboutme)/',lambda m: f'href="{prefix}{m[1]}/',raw)
 raw=raw.replace('href="/"',f'href="{prefix}"')
 for folder in ('artifacts','evidence'):
  raw=raw.replace(f'href="{folder}/',f'href="{prefix}{folder}/')
 return f'''<!doctype html><html lang="en"><head>
 <meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
 <meta name="description" content="Quantitative mechanism design and market audits. Reproducible matching, governance and finance experiments with explicit assumptions, source code and benchmark evidence.">
 <meta name="theme-color" content="#faf8f2"><title>{title} · Your Catalyst</title>
 <link rel="icon" href="{prefix}favicon.ico?v=catalyst-1" type="image/x-icon" sizes="32x32">
 <link rel="icon" href="{prefix}assets/mark.svg?v=catalyst-1" type="image/svg+xml" sizes="any">
 <link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png?v=catalyst-1" sizes="180x180">
 <script src="{prefix}assets/theme.js?v={version}"></script>
 <link rel="stylesheet" href="{prefix}assets/site.css?v={version}">
 <link rel="stylesheet" href="{prefix}assets/allocation/suite.css?v={version}">
 <script type="module" src="{prefix}assets/site.mjs?v={version}"></script>
 </head><body><a class="skip-link" href="#page-content">Skip to content</a>
 {portfolio_header(prefix,current)}
 <main id="page-content">{raw}</main>
 <footer class="site-footer"><span>Your Catalyst</span><a href="{repo}">Open the source ↗</a><span>Synthetic models. Explicit assumptions.</span></footer>
 <script data-goatcounter="https://thetarocks.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
 </body></html>'''

# Keep the homepage a concise index; full project methods remain on Projects.
front=(r/'scripts/templates/home.html').read_text()
for token,value in [('sybil',mini_sybil),('allocation',mini_da)]:
 front=front.replace('{{'+token+'}}',value)
(site/'index.html').write_text(wrap(front,'Quantitative mechanism design & market audits'))
projects=(r/'wordpress/projects.blocks.html').read_text();pos=re.search(r'<section\s+id="experiments"',projects).start();projects=projects[:pos]+overview+research+validation+finance+projects[pos:];projects=enrich(projects)
(site/'projects/index.html').write_text(wrap(projects,'Projects',1))
# Record exactly what can be reproduced from the existing public DAO summaries.
source=r/'evidence/dao-source-summary.py'
import ast,math
module=ast.parse(source.read_text());pairs=next(ast.literal_eval(node.value) for node in module.body if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='DATA' for t in node.targets))
for row in pairs:
 row['computed_strict_k_min']=math.floor((1+row['G']/row['W'])**2)+1
 row['gain_at_threshold']=(math.sqrt(row['computed_strict_k_min'])-1)*row['W']
 row['gain_one_below']=(math.sqrt(row['computed_strict_k_min']-1)-1)*row['W']
evidence={'scope':'Reconstruction from four December 2026 W/G pairs (Grants provisional). This verifies algebraic consistency, not raw-ballot provenance or a real attack.','source_url':'https://github.com/thetarocks/catalyst-lab/blob/main/evidence/dao-source-summary.py','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'condition':'(sqrt(k)-1)*W > G','cases':pairs}
(site/'evidence/sybil-boundaries.json').write_text(json.dumps(evidence,indent=2)+'\n')
# Plain-voice About: motivation and next steps, without invented feedback or endorsements.
about=f'''<div class="site-about"><div class="about-content"><div class="about-hero"><p class="research-eyebrow">About me</p><h1>Learning by<br><em>making rules run.</em></h1></div><div class="about-copy"><p>I’m Sharvina, a high school student interested in computer science, economics and finance. I got drawn to mechanism design through its parallels with real-life politics: how rules shape representation, access and influence. The JEE admissions race around me also made me curious about how fair counselling rules are. Models gave me a way to make those questions concrete.</p><p>That is the thread between these projects. An admissions rule affects access to a scarce seat. A voting rule changes whose voice carries weight. A market’s matching rule determines the price someone actually pays. I want to make those rules easier to inspect and question.</p><p>My starting point in DAO governance was quadratic voting. Editorial feedback on a rejected submission challenged the assumption that votes and capital concentration would stay fixed under a different rule. That led me to the Sybil follow-up. It taught me to ask how participants might respond to the mechanism, beyond recalculating its immediate outcome.</p><p>Next, I’d like to learn from students and DAO participants about where the models miss their experience. I also want to test richer preferences, archive the governance ballots and add identity costs to the Sybil model. Those are next steps, not completed user studies.</p></div><div class="artifact-links">{chip('Projects','/projects/')}{chip('Finance notebook',lab+'/experiments/')}{chip('DAO preprint on SSRN','https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7103878')}{chip('Source code',repo)}</div><section class="architecture-section about-topics"><p class="research-eyebrow">HOW TO READ THE WORK</p><h2>The model comes<br><em>with its boundaries.</em></h2><div class="architecture-grid"><div><h3>JoSAA</h3><p>Synthetic preferences derived from a sample cutoff table. The single-round result is established theory; the portfolio studies implementation and multi-round counterfactuals.</p></div><div><h3>DAO governance</h3><p>A public SSRN preprint anchors the governance counterfactual. The equal-split Sybil preview is a separate analytical model.</p></div><div><h3>Finance notebook</h3><p>Six established mechanisms, made interactive with seeded inputs, readable explanations, numerical checks and exports.</p></div></div></section></div>{contributions}{validation}</div>'''
(site/'aboutme/index.html').write_text(wrap(about,'About me',1))

if not honors_page.exists() or honors_page.read_bytes() != honors_original:
    honors_page.parent.mkdir(parents=True, exist_ok=True)
    honors_page.write_bytes(honors_original)
