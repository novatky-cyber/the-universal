# サイクル0007 地図の統合（Cartographer）。確認済み・修正済みの主張のみを反映する。
# 入力：/tmp/claude-0/c7/src_map.json（claims_A/B の出典を整理したもの。検証役が実在と内容を照合した主張の出典）
# 統合前の状態（cycle/0007 の分岐点）から毎回作り直す（何度実行しても同じ結果）。
import json, re, subprocess, sys
R = '/home/claude/the-universal/'
BASE = 'a573295'
def load(p): return json.loads(subprocess.check_output(['git', '-C', R, 'show', f'{BASE}:{p}']))
N = load('data/graph/nodes.json'); E = load('data/graph/edges.json'); S = load('data/sources.json')
U = load('data/understanding.json'); C = load('data/curriculum.json')
MV = '1.7'; D = '2026-12-27'; BY = 'verifier（L0007の主張照合）'; SES = 'P01-S07'
ids = {n['id']: n for n in N}; sids = {s['id'] for s in S}
SM = json.load(open(sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/c7/src_map.json'))['sources']

# ---- 書誌の訂正（Verifier の指摘による） --------------------------------------------
FIX = {
 'src.c7-r1-05': dict(author='Adrian Rice', publisher='Notices of the American Mathematical Society 71(3)', year=2024),
 'src.c7-r1-11': dict(title='A logical calculus of the ideas immanent in nervous activity', author='Warren S. McCulloch, Walter Pitts',
                      publisher='Bulletin of Mathematical Biophysics 5: 115–133', year=1943, url='https://doi.org/10.1007/BF02478259'),
 'src.c7-r1-12': dict(title='1948: Cybernetics, or, Control and Communication in the Animal and the Machine', author='MIT Libraries', publisher='MIT（MIT150 Infinite History）', year=2011),
 'src.c7-r1-13-b': dict(title='A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence（所蔵記録 102720392）', author='Computer History Museum', publisher='Computer History Museum', year=1955),
 'src.c7-r1-19': dict(title='A Theory of Adaptive Pattern Classifiers（書誌）', author='Shun-ichi Amari', publisher='IEEE Transactions on Electronic Computers EC-16(3): 299–307', year=1967),
 'src.c7-r1-29': dict(author='Nature（記事）', publisher='Nature 356: 273', year=1992),
 'src.c7-r3-08': dict(title='On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?', author='Emily M. Bender, Timnit Gebru, Angelina McMillan-Major, Shmargaret Shmitchell',
                      publisher="Proceedings of FAccT '21, pp. 610–623", year=2021, url='https://doi.org/10.1145/3442188.3445922'),
 'src.c7-c-05': dict(title='Artificial Intelligence', author='Stephanie Dick', publisher='Harvard Data Science Review', year=2019),
 'src.c7-c-20': dict(title='The AI Mirror（書評。原著は Shannon Vallor, Oxford University Press 2024）', author='Jasmine McNealy（評者）', publisher='Stanford Social Innovation Review', year=2024),
 'src.c7-c-01-b': dict(title='AAAI 2025 Presidential Panel on the Future of AI Research', author='F. Rossi（議長）ほか', publisher='AAAI', year=2025,
                       url='https://aaai.org/wp-content/uploads/2025/03/AAAI-2025-PresPanel-Report-Digital-3.7.25.pdf'),
 'src.c7-c-08-b': dict(author='W. Nekoto, V. Marivate ほか（47人）'),
 'src.c7-r3-31': dict(publisher='Lawyer Monthly', year=2026),
 'src.c7-r1-15': dict(url='https://www.saildart.org/REVIEW[W88,JMC]4'),
 'src.c7-r1-26': dict(url='https://discovery.ucl.ac.uk/10105726/3/Agar_What%20is%20science%20for,%20the%20Lighthill%20report%20and%20the%20purpose%20of%20artificial%20intelligence%20research,%20revised%20for%20BJHS.pdf'),
}
for k, v in FIX.items(): SM[k].update(v)

def kind(d):
    p = (d.get('publisher', '') + ' ' + d.get('title', '') + ' ' + d.get('url', '')).lower()
    if any(k in p for k in ['stanford encyclopedia', 'internet encyclopedia', 'mactutor', 'britannica']): return 'reference'
    if any(k in p for k in ['書評', 'reader', 'review）', 'ssir']): return 'review'
    if any(k in p for k in ['techcrunch', 'time.com', 'jurist', 'tech-ish', 'scientific american', 'spectrum', 'euronews', 'xinhua', 'new era', 'neweralive', 'nouvelliste', 'nosparlementaires', 'lawyer monthly', 'courthousenews', 'akin gump', 'burges']): return 'news'
    if any(k in p for k in ['iea', 'united nations', 'un.org', '内閣府', '総務省', '文化庁', 'cao.go.jp', 'europa.eu', 'consilium', 'federalregister', 'bis.gov', 'congressional research', 'everycrsreport', 'ilo', 'cac.gov', 'assemblee', 'nobelprize', 'acm', 'computer history', 'ipsj', 'aist', 'judiciary', 'nationalarchives', 'sec.gov', 'elaws', 'gmu.edu', 'stanford hai', 'hai.stanford']): return 'agency'
    if any(k in p for k in ['press', 'yale', 'cambridge university']): return 'textbook'
    return 'primary'

def reg(sid):
    if sid in sids: return
    d = SM[sid]
    url = d.get('url') or ''
    if not re.match(r'^https?://\S+$', url): url = ''
    S.append(dict(id=sid, title=d['title'], author=d.get('author') or '', publisher=d.get('publisher') or '', year=d.get('year'),
                  url=url, kind=kind(d), existence='verified', checked_at=D,
                  note='サイクル0007 の Researcher が提示し、Verifier が実在と内容を照合（L0007の主張照合）。'))
    sids.add(sid)
def need(ss):
    for s in ss:
        if s not in sids: reg(s)
    return ss
for vol in ('lesson_a.md', 'lesson_b.md'):
    txt = open(R + 'content/cycles/0007/' + vol).read()
    for m in sorted(set(re.findall(r'\[\[src:([a-z0-9-]+)\]\]', txt))):
        sid = 'src.' + m
        if sid not in sids:
            if sid not in SM: raise SystemExit('UNKNOWN SOURCE ' + sid)
            reg(sid)

for x in S:
    if x['id'] == 'src.openai-chatgpt': x['note'] = 'OpenAI の公式発表（2022-11-30）。L0007 で使用（サイクル0007 の Verifier が照合）。'; x['checked_at'] = D

# ---- helpers ----------------------------------------------------------------
def ver(): return {"status": "verified", "date": D, "by": BY}
def T(s, e, label, unc=None):
    t = {"start_ya": 2026 - s, "end_ya": (2026 - e) if e is not None else None, "label": label}
    if unc: t['uncertainty'] = unc
    return t
def upd(i, change, reason, **kw):
    n = ids[i]; n.update(kw); n['verification'] = ver(); need(n['sources'])
    if SES not in n.setdefault('curriculum', []): n['curriculum'].append(SES)
    n.setdefault('history', []).append({"map_version": MV, "change": change, "reason": reason})
def add(i, typ, ja, en, summary, domains, level, parent, time, epi, conf, sources, target=2, persp=None):
    if i in ids: raise SystemExit('dup ' + i)
    n = dict(id=i, type=typ, title={"ja": ja, "en": en}, summary=summary, domains=domains, level=level, parent=parent, time=time,
             epistemic=epi, confidence=conf, sources=need(sources), verification=ver(), target_level=target, curriculum=[SES],
             history=[{"map_version": MV, "change": "作成", "reason": "サイクル0007（L0007 学問体系と生成AIの位置）の確認済みの主張から"}])
    if persp: n['perspectives'] = persp
    N.append(n); ids[i] = n

# ---- 既存ノードの訂正・深化 --------------------------------------------------------
upd('thm.ai-history', '要約と出典を更新', '1843年の注記から2026年までの六つの流れ（計算と情報・記号AI・ニューラルネット・言語と統計・生成AI・制度）として整理（L0007）',
    summary='計算とは何か（ラブレス1843、チューリング1936）、情報とは何か（シャノン1948）という問いから、人工ニューロン（1943）、記号AIとニューラルネットの二つの道、期待と失望の周期（「AIの冬」）、統計への転換（1990年代）、深層学習の再起（2012）、Transformer（2017）、生成AIの製品化（2022）までの流れ。一本道ではなく、合流と分岐をくり返した。',
    time=T(1843, 2026, '1843年〜現在'),
    sources=['src.c7-r1-05', 'src.c7-r1-07', 'src.shannon1948', 'src.nilsson2009', 'src.vaswani2017', 'src.dartmouth-ai'])
upd('evt.mechanical-calculation', '出典を登録し、ラブレスの注記を追加', '出典なしだった（L0007）',
    summary='17〜19世紀、機械式計算機、数理論理、統計、確率の研究が進んだ。1842〜43年、ラブレスはバベッジの解析機関についての論文を英訳し、注記A〜G（約41ページ）を加えた。注記Gにはベルヌーイ数を計算する手順と、解析機関は何かを独創するものではないという趣旨の文がある。解析機関は完成しなかった。「世界初のプログラマー」という評価は論争的。',
    sources=['src.c7-r1-05'])
upd('evt.computation-theory', '出典を登録し、合流の中身を明記', '要約から合流の中身が見えず、出典もなかった（R1の指摘、L0007）',
    summary='20世紀前半〜半ば、計算理論（チューリング1936）、人工ニューロンの論理モデル（マカロックとピッツ1943）、情報理論（シャノン1948：情報を確率で測り、単語の連なりの確率で英語を近似した）、サイバネティクス（ウィーナー1948）が現れ、数学・論理学・神経科学・工学が合流した。',
    time=T(1936, 1950, '1936〜1950年'),
    sources=['src.c7-r1-07', 'src.c7-r1-11', 'src.shannon1948', 'src.c7-r1-12'])
upd('evt.dartmouth', '訂正（中）：単純化を修正', '「1956年、研究分野が形成された」は単純化しすぎ。語は1955年の提案書で、1956年の会は出入り自由の研究会。提案書は「ニューロン網」も含む（R1-13〜16、Dick 2019）',
    title={'ja': 'ダートマスの提案書と研究会', 'en': 'Dartmouth proposal (1955) and workshop (1956)'},
    summary='「人工知能」の語は1955年8月31日付の研究会の提案書（マッカーシー、ミンスキー、ロチェスター、シャノン）で生まれた。提案書は知能の特徴は機械で模倣できるほど精密に記述できるという「推測」を掲げ、研究テーマに「ニューロン網」も含めた。1956年6〜8月の研究会は出入り自由で、全期間いたのは3人だけだった。AI研究の象徴的な出発点とされるが、考えの源流はサイバネティクスやシステム工学など、より広い。',
    time=T(1955, 1956, '1955〜56年'), epistemic='fact', confidence='high',
    sources=['src.c7-r1-13', 'src.c7-r1-14', 'src.c7-r1-14-b', 'src.c7-r1-15', 'src.c7-c-05'],
    perspectives=[{'label': '科学史', 'view': '標準的な通史はダートマスの意義を誇張しがちで、提唱者は戦後のシステム工学とサイバネティクスの伝統に根ざしていた（ディック）', 'sources': ['src.c7-c-05']}])
upd('con.symbolic-and-statistical-ai', '訂正（中）：並行の実態と起点を補足', '「並行して発展」は資金と注目の偏り・論争を落とし、統計側の起点は1960年代より前（R1の指摘、L0007）',
    summary='知識を記号と規則で書く記号AIと、データから重みを学ぶニューラルネット・統計的手法は、1950年代から並んで研究された。ただし対等ではなく、注目と資金は時期によって大きく偏った（『パーセプトロン』1969の論争、二度の「冬」）。言語処理では1990年前後から統計的な方法（IBM の統計的翻訳1990）が主流になっていった。',
    time=T(1956, 2010, '1950年代〜2000年代'), epistemic='debate', confidence='medium',
    sources=['src.c7-r1-17', 'src.c7-r1-18', 'src.c7-r1-31', 'src.nilsson2009'])
upd('evt.deep-learning', '訂正（中）：原因の単一化を修正', '原因をGPU・データ・計算資源に限っていた。アルゴリズムの蓄積、人手のラベル付け、ハードウェアの宝くじを追加（R1・C-02、L0007）',
    summary='2010年代、深層学習が画像・音声・言語で大きく進展した。2012年の AlexNet（GPU 2枚で学習し、画像認識で2位に大差）が転機とされる。数十年前からのアルゴリズム（誤差逆伝播法、畳み込みネット）、人手でラベル付けした大規模データ（ImageNet）、ゲーム用に作られたGPUの転用が重なった。2018年度のチューリング賞（ベンジオ、ヒントン、ルカン）と2024年のノーベル物理学賞（ホップフィールド、ヒントン）で制度的にも評価された。',
    time=T(2006, 2019, '2010年代'),
    sources=['src.c7-r1-34b', 'src.c7-r1-34a', 'src.c7-r1-35', 'src.c7-r1-36', 'src.c7-c-02'])
upd('evt.transformer', '訂正（低）：時点を分ける', '2017年の出来事と、その後の評価が一文に混ざっていた（R1-34d）',
    summary='2017年6月、ヴァスワニら8人が、注意機構だけで文章を変換するモデル Transformer を提案した。並列化しやすく、翻訳で当時の最高成績を短い学習時間で達成した。その後、大規模言語モデルの基盤として広く使われるようになった。',
    time=T(2017, 2017, '2017年'), sources=['src.vaswani2017'])
upd('con.llm', '訂正（中）：事前学習と事後学習を区別', '要約が事前学習だけの説明で、事後学習（指示への追従の調整・RLHF・推論のための強化学習）が抜けていた（R2の指摘、L0007）',
    summary='大量の文章で「次の語」を予測するよう事前学習し、その後、人の評価による調整（RLHF など）や強化学習などの事後学習で、指示に従う・安全に答える・長く考えるといった振る舞いを身につけたモデル。いまの多くは画像や音声も扱う。学習の目標が単純であることと、内部に何が形成されるかは別の問題で、後者は論争中。',
    epistemic='fact', confidence='high',
    sources=['src.c7-r2-01', 'src.c7-r2-04', 'src.c7-r2-08', 'src.vaswani2017'])
upd('con.big-data', '出典を登録し、偏りと枯渇の予測を追加', '出典なし。データの言語的偏りと枯渇の予測が抜けていた（R2・C-09、L0007）',
    summary='インターネットの普及で蓄積された大量の文章や画像が、機械学習の学習材料になった。非営利団体 Common Crawl は2008年からウェブを収集・公開しているが、そのデータは英語に偏っていると自ら認めている。人間が書いた公開テキストは2026〜2032年に使い切るという予測もある（Epoch AI 2024）。',
    sources=['src.c7-r2-22', 'src.c7-c-09', 'src.c7-r2-23'])
upd('con.gpu-compute', '出典を登録し、伸びと集中を追加', '出典なし。計算量の伸びと集中、GPU の転用の偶然性が抜けていた（R2・C-02・C-10、L0007）',
    summary='並列計算に強いGPU（もとはゲームとグラフィックス用）が深層学習に転用され、学習の大規模化を可能にした。注目すべきAIモデルの学習計算量は2010年以降年4〜5倍で伸び、チップの効率の伸び（年数十%）との差は台数と支出で埋められてきた。世界のAI計算能力の71%を大手クラウド5社が所有する（Epoch AI 2026）。',
    sources=['src.c7-r2-07', 'src.c7-r2-13', 'src.c7-c-02', 'src.c7-c-10'])
upd('evt.chatgpt', '訂正（中）：日付・中身・数値に出典', '日付・数値・出典がなく、新しい発明ではなかった点が抜けていた（R2の指摘、L0007）',
    summary='2022年11月30日、OpenAI は GPT-3.5 系のモデルを RLHF で対話向けに調整した ChatGPT を、無料の対話画面で公開した。新しい種類の技術の発明ではなく、公式発表自身がもっともらしい誤りなどの限界を挙げていた。2026年2月の同社の発表では週間利用者は9億人超（定義は非公開の自己申告）。',
    time=T(2022, 2022, '2022年11月30日'), confidence='high',
    sources=['src.openai-chatgpt', 'src.c7-r2-11'])
upd('evt.agents-multimodal', '深化：起点と2026年12月時点の状況', '推論モデルの起点と、時点つきの最新状況を追加（R2、L0007）',
    summary='2024〜2026年、答える前に長く「考える」よう調整した推論モデル（o1 2024年9月、DeepSeek-R1 2025年1月）、画像や音声も扱うマルチモーダル化、道具を使って長い作業をこなすエージェント化が進んだ。2026年12月時点で、主要各社の新モデルはいずれもコーディング・コンピューター操作・長時間の自律作業を特徴とする。コンピューター操作の第三者評価では2025年に66.3%で、人の基準（72.35%）には届いていない。',
    time=T(2024, None, '2024年〜'),
    sources=['src.c7-r2-24', 'src.c7-r2-25', 'src.c7-r2-27', 'src.c7-r2-27-b', 'src.c7-r2-27-c', 'src.c7-r2-28-b'])
upd('con.ai-energy-demand', '訂正（中）：数値を追加', '数値がなかった。IEA の推計を追加し、制約が送電網・許認可・チップなどで現実化しつつあることを追記（R2、L0007）',
    summary='世界のデータセンターの電力消費は2024年に約415TWh（世界の約1.5%）、2025年に485TWh（AI向けは前年比50%増）と推計され、2030年に約950TWh（約3%）へ倍増する見通し（IEA）。送電網への接続、許認可、先端チップ、ガスタービンなどの供給制約が伸びの速さを左右する。地域に集中するため局所的な影響は大きい。水の使用の推計もあるが幅が大きい。',
    epistemic='theory', confidence='medium',
    sources=['src.c7-r2-30', 'src.c7-r2-21', 'src.c7-r2-21-b', 'src.c7-c-16', 'src.iea-energy-ai'])
upd('q.why-genai-2020s', '出典を登録し、成立条件の整理を追加', 'L0007の中心の問い。成立条件マップの要約を追加',
    summary='なぜ生成AIは2020年代に急速に発展・普及したのか。L0007の整理では、技術（Transformer、事前学習と調整）、計算と資本（学習計算量の年4〜5倍の伸び、投資の集中）、データ（ウェブ規模の文章）、人の労働（評価とラベル付け）、制度（研究資金・著作権・規制）、偶然（ゲーム用GPUの転用）が積み重なった。どれが必要条件かは反実仮想で確かめにくい。',
    sources=['src.c7-r2-05', 'src.c7-r2-08', 'src.c7-r2-13', 'src.c7-c-02', 'src.c7-c-10', 'src.c7-c-01'])
upd('thm.mind', '出典を登録し、脳の数値を追加', '出典なしだった（L0007）',
    summary='人間の知能はどう成り立つか。成人男性の脳は約861億のニューロンをもち（アゼヴェドら2009）、約20Wで動く。AIの知能との共通点・相違点を考える基盤。',
    sources=['src.c7-r3-01', 'src.c7-r3-02'])
upd('q.human-vs-ai-intelligence', '出典を登録し、比較の材料を追加', '出典なしだった（L0007）',
    summary='人間の知能とAIの知能の共通点と相違点は何か。エネルギー（脳は約20W）、学習する言葉の量（子どもは20歳までに約2×10⁸語、LLM は10¹¹〜10¹³トークン）、仕組みのいずれでも桁違いに異なる。人間が少ないデータで言語を学べる理由は未解決。',
    sources=['src.c7-r3-02', 'src.c7-r3-03', 'src.c7-r3-04'])
upd('q.ai-vs-past-revolutions', '出典を登録', '汎用技術・生産性の逆説の資料を追加（L0007）',
    summary='AI革命は過去の技術革新と何が似て、何が異なるか。電化では生産性に効くまで数十年かかったという研究があり、情報技術でも「生産性の逆説」が論じられた。生成AIを汎用技術とみる研究もある。普及の速さと、言葉という能力を扱う点が違う可能性がある。',
    sources=['src.david1990', 'src.c7-r3-17', 'src.c7-r3-13', 'src.c7-c-12-c'])
upd('thm.ai-economy', '出典を登録し、推計の割れ方を追加', '出典なしだった（L0007）',
    summary='AIによって生産性・雇用・賃金・企業利益がどう変わるか。顧客対応で解決件数が15%上がった研究、労働市場全体では賃金・労働時間への効果がほぼゼロだった研究、10年で全要素生産性の上昇は最大0.66%とする推計など、測る単位と時期で結果が大きく割れる。因果の推定が難しい領域。',
    sources=['src.c7-r3-14', 'src.c7-r3-16', 'src.c7-r3-15', 'src.c7-c-18'])
upd('thm.ai-governance', '範囲を拡張し出典を登録', '要約が国家競争・安全保障に限られ、著作権・労働・連邦と州の争いが入っていなかった（R3の指摘、L0007）',
    summary='AIを誰が開発・支配・規制するのか。地域ごとの規制の型（EU のリスク規制、日本の推進法、米国の産業主導と連邦・州の争い、中国の内容管理）、国際的な枠組み（広島AIプロセス、国連の科学パネルと対話）、輸出規制、著作権、データ作業の労働を扱う。',
    sources=['src.c7-r3-18', 'src.c7-r3-21', 'src.c7-r3-23', 'src.c7-r3-25', 'src.c7-r3-27'])
upd('con.disciplinary-evidence', '出典を登録し、内容を具体化', '出典なしだった（L0007）',
    summary='学問は対象だけでなく、証拠と確かめ方で違う。形式科学は証明（実践は非形式的な部分を含む）、自然科学は観測・実験・数理モデル（方法は多元的）、歴史学は史料からの間接的な推論、社会科学は統計・因果推論と解釈（自然主義と解釈主義の論争）、哲学は概念分析と論証、芸術研究は作品分析と批評。',
    sources=['src.c7-r1-01', 'src.c7-r1-02', 'src.c7-r1-03', 'src.c7-r1-04'])

# ---- 新規ノード（20） -------------------------------------------------------------
add('evt.turing-1950', 'event', 'チューリング「計算する機械と知能」と模倣ゲーム', 'Turing (1950) and the imitation game',
    'チューリングは1950年、「機械は考えるか」を、文字のやりとりだけで人間と機械を見分けさせる「模倣ゲーム」に置き換え、約50年後には平均的な質問者が5分で正しく見抜ける確率が70%以下になると予想した。ラブレスの「機械は独創しない」という見方にも応じた。合格を思考の十分条件とはしない見方が多い。2025年の実験では人物設定を与えた GPT-4.5 が73%の確率で人間と判定された（査読前）。',
    ['D02', 'D08'], 3, 'thm.ai-history', T(1950, 1950, '1950年'), 'debate', 'high',
    ['src.c7-r1-06', 'src.c7-r3-05', 'src.c7-r3-06'])
add('evt.artificial-neurons', 'event', '人工ニューロンとパーセプトロン（1943〜1969）', 'Artificial neurons and the perceptron',
    'マカロックとピッツ（1943）は神経細胞を単純な論理素子とみなす論理計算を示し、ローゼンブラット（1958）は学習機械パーセプトロンを脳のモデルとして発表した。ミンスキーとパパートの『パーセプトロン』（1969）が研究を止めたという通説には、資金と支持者の配分を重視する異論がある（オラサラン1991）。ソ連のイヴァフネンコ（1965）、日本の甘利（1967）にも多層の学習の研究がある。',
    ['D02', 'D03'], 3, 'thm.ai-history', T(1943, 1969, '1943〜1969年'), 'debate', 'medium',
    ['src.c7-r1-11', 'src.c7-r1-17', 'src.c7-r1-18', 'src.c7-c-04', 'src.c7-r1-19'])
add('evt.ai-winters', 'event', 'AIの冬：期待と失望の周期', 'AI winters',
    'AIへの期待がしぼみ、資金や活動が減った時期の通称。英国のライトヒル報告（1973）は組合せ爆発を一般的な障害とし、とくにロボット研究の進展を厳しく評価した。1980年代末には AI 企業の閉鎖が相次ぎ、DARPA の基礎AI計画の予算は1987〜89年に4,700万ドルから3,100万ドルに減った。時期・深さ・原因の評価は国と分野で異なり論争的で、研究は「機械学習」の名などで続いた。',
    ['D04', 'D02'], 3, 'thm.ai-history', T(1973, 1993, '1970年代・1980年代末〜1990年代前半', '区切りは論争的'), 'debate', 'medium',
    ['src.c7-r1-25', 'src.c7-r1-26', 'src.nilsson2009', 'src.c7-r1-30'])
add('con.expert-systems', 'concept', 'エキスパートシステム', 'Expert systems',
    '専門家の知識を「もし〜なら〜」の規則として書き込んだシステム。1980年代に期待を集め、DEC 社の R1（XCON）は1980年に772の規則で受注構成を自動化し、1989年までに約17,500の規則に膨らんだ。規則が増えるほど保守が難しくなり、多くの企業が廃業・買収・方針転換に至った。',
    ['D04', 'D02'], 4, 'con.symbolic-and-statistical-ai', T(1980, 1990, '1980年代'), 'fact', 'high',
    ['src.c7-r1-27', 'src.nilsson2009'])
add('evt.fifth-generation', 'event', '第五世代コンピュータ・プロジェクト', 'Fifth Generation Computer Systems project',
    '通商産業省が1982年に始め、ICOT が推進した日本の国家プロジェクト（〜1992）。論理プログラミングで並列処理と知識情報処理を組み合わせることを目指し、最大512プロセッサの並列推論マシンを作った。予算は出典により約540億円〜4億ドル超と幅がある。評価は「商業的には失敗」から「構想は成功、ハードウェアが課題」まで割れ、米英欧の研究政策を動かした。',
    ['D04', 'D06'], 3, 'evt.ai-winters', T(1982, 1992, '1982〜1992年'), 'debate', 'medium',
    ['src.c7-r1-28', 'src.c7-r1-29', 'src.c7-r1-29-b', 'src.c7-r1-29-c', 'src.nilsson2009'])
add('con.statistical-nlp', 'concept', '統計的言語処理と分布仮説', 'Statistical NLP and the distributional hypothesis',
    '語の意味は使われる文脈の分布から分かるという分布仮説（ハリス1954、ファース1957）と、大量の文章から確率を推定する方法が合流した流れ。シャノン（1948）の単語の連なりによる英語の近似、IBM の統計的機械翻訳（1990）、word2vec（2013）へと続く。長尾真の用例ベース翻訳（1984）はデータ中心の別の源流。',
    ['D02', 'D09'], 3, 'con.symbolic-and-statistical-ai', T(1948, 2013, '1948〜2013年'), 'theory', 'medium',
    ['src.shannon1948', 'src.c7-r1-31', 'src.c7-r1-32', 'src.c7-r1-33', 'src.c7-c-06'])
add('evt.backpropagation', 'event', '誤差逆伝播法：先行研究と1986年の普及', 'Backpropagation',
    '出力と正解の誤差を逆向きにたどって多層のネットの重みを調整する方法。1986年のラメルハート、ヒントン、ウィリアムズの Nature 論文で広く知られた。数学的な核（自動微分の逆モード）は1970年のリンナインマーの修士論文、1974年のウェアボスの博士論文などにさかのぼり、甘利（1967）の確率的勾配法の研究もある。誰を発明者とするかは論争。',
    ['D02', 'D04'], 3, 'evt.deep-learning', T(1970, 1986, '1970〜1986年'), 'debate', 'medium',
    ['src.c7-r1-21', 'src.c7-r1-22', 'src.c7-r1-22-b', 'src.c7-r1-19'])
add('evt.imagenet-alexnet', 'event', '畳み込みネット、ImageNet、AlexNet', 'CNNs, ImageNet and AlexNet',
    '福島邦彦のネオコグニトロン（1980）、ルカンらの郵便番号認識（1989）に続き、デンらが人のクラウドソーシングで画像を確認した大規模データ ImageNet（2009）を作った。2012年、AlexNet は GTX 580 を2枚使って5〜6日で学習し、画像認識コンテストで上位5位の誤り率15.3%（2位26.2%）を記録した。',
    ['D02', 'D04'], 3, 'evt.deep-learning', T(1980, 2012, '1980〜2012年'), 'fact', 'high',
    ['src.c7-r1-20', 'src.c7-r1-23', 'src.c7-r1-34a', 'src.c7-r1-34b'])
add('evt.alphago', 'event', 'AlphaGo', 'AlphaGo',
    'DeepMind の囲碁プログラム。手を選ぶネットと局面を評価するネットを、人間の棋譜からの学習と自己対戦の強化学習で訓練し、古典的な探索と組み合わせた（Nature 2016年1月）。2016年3月に李世乭九段に4勝1敗。学習と探索の組み合わせで、「記号対ニューラルネット」の二分法では捉えきれない例。',
    ['D02', 'D04'], 4, 'evt.deep-learning', T(2016, 2016, '2016年'), 'fact', 'high',
    ['src.c7-r1-34c', 'src.c7-r1-34c-b'])
add('evt.pretrained-lm', 'event', '事前学習モデルと GPT-3（2018〜2020）', 'Pre-trained language models and GPT-3',
    '2018年、OpenAI の GPT と Google の BERT が、大量の文章で事前学習し課題に合わせて微調整する方式を定着させた。2019年の GPT-2 は悪用の懸念から段階的に公開された。2020年の GPT-3（1750億パラメータ）は、指示と数個の例を文章で与えるだけで多くの課題をこなし、「一つのモデルに文章で頼む」使い方を示した。論文自身が試験問題の混入の懸念を認めていた。',
    ['D02', 'D04'], 3, 'thm.ai-history', T(2018, 2020, '2018〜2020年'), 'fact', 'high',
    ['src.c7-r2-01', 'src.c7-r2-02', 'src.c7-r2-03', 'src.c7-r2-04'])
add('con.scaling-laws', 'concept', 'スケーリング則', 'Scaling laws',
    'モデルの大きさ・データ量・計算量を増やすと、言語モデルの誤差がべき乗則に従って規則的に下がるという経験則（カプランら2020）。最適な大きさとデータ量の比はホフマンら（2022、Chinchilla）で改訂された。なぜ成り立つかの理論はない。規模を大きくすると新しい能力が急に現れる「創発」には、評価指標の選び方による見かけだという有力な批判がある。',
    ['D02', 'D05'], 3, 'con.llm', T(2020, 2022, '2020年〜'), 'theory', 'medium',
    ['src.c7-r2-05', 'src.c7-r2-06', 'src.c7-c-03'],
    persp=[{'label': '規模でどこまで行けるか', 'view': '計算を活用する汎用的な方法が長い目で勝つ（サットン2019）。一方、学会員調査では規模の拡大だけで汎用的な知能に至ることに懐疑的な回答が76%（AAAI 2025）', 'sources': ['src.c7-c-01', 'src.c7-c-01-b']}])
add('con.rlhf', 'concept', '事後学習と RLHF（人間のフィードバックによる強化学習）', 'Post-training and RLHF',
    '人がモデルの回答に順位を付けたデータを報酬にしてモデルを調整する方法。InstructGPT（2022）では、調整した13億パラメータのモデルの回答が1750億パラメータの GPT-3 より人に好まれた。事前学習の能力と、使える製品にする事後学習が別の工程であることを示した。評価・ラベル付けの人の労働に依存し、ケニアの作業者の低賃金と精神的負担が報じられた（報道と委託先の主張は食い違う）。',
    ['D02', 'D05'], 3, 'con.llm', T(2022, None, '2022年〜'), 'fact', 'high',
    ['src.c7-r2-08', 'src.c7-r3-33', 'src.c7-r3-35'])
add('con.compute-concentration', 'concept', '計算資源の伸びと集中', 'Growth and concentration of compute',
    '最前線の言語モデルの学習計算量は2020年以降年5倍、学習費用は年3.5倍で伸びた（Epoch AI 2026）。世界のAI計算能力の71%を大手クラウド5社が所有し、2025年の注目すべきモデルの91%超が企業製だった（AI Index 2026）。チップ・製造・装置・クラウドの各段階で少数の企業への集中が指摘され、規模の経済という反対の見方もある。',
    ['D05', 'D04'], 3, 'con.gpu-compute', T(2010, None, '2010年代〜'), 'fact', 'medium',
    ['src.c7-r2-07', 'src.c7-r2-13', 'src.c7-c-07-b', 'src.c7-c-10'])
add('con.ai-investment', 'concept', 'AIへの投資と産業の構造', 'AI investment and industry structure',
    '2025年の世界の企業によるAI投資は約5817億ドルで、米国約2859億ドル、欧州約209億ドル、中国約124億ドル（AI Index 2026。中国は国家資金を十分に反映しない可能性）。NVIDIA の2026年8〜10月期のデータセンター部門の売上は1076億ドル。学習1回分の費用は GPT-4 で約7900万ドルと推計される。投資の回収が見通しどおり進むかは論争。',
    ['D05', 'D04'], 3, 'q.why-genai-2020s', T(2020, None, '2020年代'), 'fact', 'medium',
    ['src.c7-r2-18', 'src.c7-r2-15', 'src.c7-r2-20', 'src.c7-r2-21'])
add('con.reasoning-models', 'concept', '推論モデルと推論時の計算', 'Reasoning models and test-time compute',
    '答える前に長い思考の連鎖を生成するよう強化学習で調整したモデルの通称。o1（2024年9月）は学習時と使うときの両方の計算を増やすと性能が上がるとし、DeepSeek-R1（2025年1月公開、同年9月 Nature）は人の手本なしの強化学習で自己点検の振る舞いが現れたと報告した。R1 の約29.4万ドルという学習費用は限定的な数字。「推論」は人間の推論と同じとは限らない。',
    ['D02', 'D04'], 3, 'con.llm', T(2024, None, '2024年〜'), 'fact', 'medium',
    ['src.c7-r2-24', 'src.c7-r2-25', 'src.c7-r2-26'])
add('con.hallucination', 'concept', '作話（ハルシネーション）と評価の難しさ', 'Hallucination and the difficulty of evaluation',
    '言語モデルがもっともらしい誤りを自信をもって述べること。OpenAI の分析（2025）は、低頻度の事実の予測の難しさと、正答率だけの採点が当てずっぽうを有利にすることを原因に挙げた。評価には飽和・試験問題の混入・無効な問題の問題がある（AI Index 2026）。「幻覚」は比喩で、「でたらめ（bullshit）」と呼ぶべきだという主張もある。',
    ['D02', 'D08'], 3, 'con.llm', None, 'theory', 'medium',
    ['src.c7-r2-33', 'src.c7-r2-28-b', 'src.c7-c-14', 'src.c7-c-14-b'])
add('con.understanding-debate', 'concept', 'LLMは「理解」しているか', 'Do LLMs understand?',
    'サールの中国語の部屋（1980）、ベンダーらの「確率的オウム」（2021）は記号操作・統計だけでは意味に足りないとする。オセロの研究は内部に盤面を表す世界モデルが生じることを示し、厳しい評価の研究はその世界モデルが一貫せず脆いことを示した。自然言語処理の研究者の意見はほぼ半々。意識については、現在のAIにはないが作る障壁はないとする報告（2023）があり、前提によって結論が変わる。',
    ['D08', 'D03', 'D02'], 3, 'q.human-vs-ai-intelligence', None, 'debate', 'medium',
    ['src.c7-r3-07', 'src.c7-r3-08', 'src.c7-r3-09', 'src.c7-r3-10', 'src.c7-c-13', 'src.c7-r3-12'])
add('con.ai-regulation', 'concept', 'AI規制の型（EU・日本・米国・中国）と国際的な枠組み', 'Models of AI regulation',
    'EU のAI法（2024年発効、段階適用。2026年の改正で高リスクの義務を2027〜28年に延期し、禁止事項を追加）、日本の AI推進法（2025年全面施行、罰則なし）と人工知能基本計画、米国の大統領令（2025年、州法への対抗）、中国の生成AI暫定弁法（2023年施行）。国際的には広島AIプロセス（2023）、国連のAI科学パネルとグローバル対話（2025年決議）。',
    ['D06', 'D05'], 3, 'thm.ai-governance', T(2023, None, '2023年〜'), 'fact', 'high',
    ['src.c7-r3-18', 'src.c7-r3-19', 'src.c7-r3-20', 'src.c7-r3-21', 'src.c7-r3-22', 'src.c7-r3-23', 'src.c7-r3-25', 'src.c7-r3-26', 'src.c7-r3-27'])
add('con.ai-copyright', 'concept', 'AIの学習と著作権', 'AI training and copyright',
    '米国では、合法に購入した書籍での学習をフェアユースとし海賊版の保存はそうでないとした判断（2025）と15億ドルの和解（2026年承認、判例ではない）、生成しないAIの学習のフェアユースを否定した控訴審（2026）がある。英国の控訴院（2026年12月）はモデルの重みは侵害複製物でないとした。日本の著作権法30条の4は非享受目的の利用を原則認める。判断は国・事案・学習の場所で分かれる。',
    ['D06', 'D09'], 3, 'thm.ai-governance', T(2024, None, '2024年〜'), 'debate', 'medium',
    ['src.c7-r3-28', 'src.c7-r3-29', 'src.c7-r3-30', 'src.c7-r3-31', 'src.c7-r3-32'])
add('con.chip-export-controls', 'concept', '先端半導体と計算能力の輸出規制', 'Export controls on advanced chips and compute',
    '米国は2022年10月に先端半導体と製造装置の対中輸出を規制し、2023・2024年に強化した。2025年以降、売上の一部納付を条件に一部チップの販売を認める方向に変わったが、中国は独自の輸入許可制度を設けた。2026年11月には海外のデータセンター経由の計算能力の提供も許可制にした。安全保障と産業利益の間で政策が揺れている。',
    ['D06', 'D04'], 3, 'thm.ai-governance', T(2022, None, '2022年〜'), 'fact', 'medium',
    ['src.c7-r3-36', 'src.c7-r3-37'])

# ---- エッジ ---------------------------------------------------------------------
nxt = max(int(e['id'].split('.')[1]) for e in E) + 1
def edge(a, b, typ, epi, note, srcs):
    global nxt
    assert a in ids and b in ids, (a, b)
    E.append(dict(id='e.%04d' % nxt, **{'from': a, 'to': b}, type=typ, epistemic=epi, note=note, sources=need(srcs))); nxt += 1
edge('evt.computation-theory', 'evt.turing-1950', 'precedes', 'fact', 'チューリング機械（1936）の定義の上に、1950年の「機械は考えるか」の問いが立てられた', ['src.c7-r1-07', 'src.c7-r1-06'])
edge('evt.mechanical-calculation', 'evt.turing-1950', 'raises', 'debate', 'ラブレスの「機械は独創しない」という注記に、チューリングが1950年に応じた', ['src.c7-r1-06'])
edge('evt.computation-theory', 'evt.artificial-neurons', 'enables', 'fact', '神経細胞を論理素子とみなす発想は、論理学・計算理論・神経科学の合流から生まれた', ['src.c7-r1-11'])
edge('evt.artificial-neurons', 'evt.dartmouth', 'precedes', 'fact', 'ダートマスの提案書は研究テーマに「ニューロン網」を含めていた', ['src.c7-r1-13'])
edge('evt.dartmouth', 'con.symbolic-and-statistical-ai', 'enables', 'theory', '「人工知能」という名前のもとで研究共同体が形成された（起点としての意義は誇張されがちとする指摘もある）', ['src.c7-r1-13', 'src.c7-c-05'])
edge('con.expert-systems', 'evt.ai-winters', 'causes', 'debate', '規則の保守の難しさと期待の過大さが1980年代末の後退につながった（深さの評価は論争）', ['src.nilsson2009'])
edge('evt.fifth-generation', 'evt.ai-winters', 'part_of', 'debate', '1980年代の各国の大型計画と、その評価の分かれ方', ['src.c7-r1-29', 'src.nilsson2009'])
edge('evt.artificial-neurons', 'evt.backpropagation', 'precedes', 'fact', '多層のネットを学習させる問題が、誤差逆伝播法で実用的に解かれた', ['src.c7-r1-21', 'src.c7-r1-18'])
edge('evt.backpropagation', 'evt.imagenet-alexnet', 'enables', 'fact', 'AlexNet は誤差逆伝播法で学習した深い畳み込みネットだった', ['src.c7-r1-34b', 'src.c7-r1-23'])
edge('con.gpu-compute', 'evt.imagenet-alexnet', 'enables', 'theory', 'ゲーム用GPUの転用が深い畳み込みネットの学習を実用にした（ハードウェアの宝くじ）', ['src.c7-r1-34b', 'src.c7-c-02'])
edge('evt.imagenet-alexnet', 'evt.alphago', 'precedes', 'fact', '深層学習の再起ののち、学習と探索を組み合わせた AlphaGo が囲碁で人間の第一人者に勝った', ['src.c7-r1-34c'])
edge('con.statistical-nlp', 'evt.transformer', 'precedes', 'theory', '分布仮説・統計的言語モデル・語のベクトルの流れの上に、注意機構による言語モデルが立った', ['src.c7-r1-33', 'src.vaswani2017'])
edge('evt.transformer', 'evt.pretrained-lm', 'enables', 'fact', 'GPT と BERT は Transformer を大量の文章で事前学習したモデルだった', ['src.c7-r2-01', 'src.c7-r2-02'])
edge('con.scaling-laws', 'evt.pretrained-lm', 'supports', 'theory', '規模を大きくすると誤差が規則的に下がるという経験則が、GPT-3 規模のモデルへの投資の見通しを与えた', ['src.c7-r2-05'])
edge('con.scaling-laws', 'con.compute-concentration', 'causes', 'hypothesis', '規模の拡大の見通しが、計算資源への巨額の投資と少数企業への集中を後押ししたという解釈（動機の実証は未確認）', ['src.c7-r2-13', 'src.c7-c-10'])
edge('evt.pretrained-lm', 'con.rlhf', 'precedes', 'fact', 'InstructGPT は GPT-3 を人の評価で調整したもの', ['src.c7-r2-08'])
edge('con.rlhf', 'evt.chatgpt', 'enables', 'fact', 'ChatGPT は GPT-3.5 系の基盤を RLHF で対話向けに調整したもの', ['src.openai-chatgpt'])
edge('evt.internet', 'evt.chatgpt', 'enables', 'hypothesis', 'インターネットとスマートフォンの普及が、無料の対話画面の急速な普及を支えたという解釈', ['src.c7-r2-18'])
edge('evt.internet', 'con.big-data', 'enables', 'fact', 'ウェブの文章が収集・公開され、学習データになった（英語に偏る）', ['src.c7-r2-22', 'src.c7-c-09'])
edge('con.big-data', 'evt.pretrained-lm', 'requires', 'fact', '事前学習はウェブ規模の文章を前提とした', ['src.c7-r2-03', 'src.c7-r2-04'])
edge('con.rlhf', 'evt.agents-multimodal', 'precedes', 'fact', '人の評価による調整の後、正解に報酬を与える強化学習で長く考えるよう調整する方式が加わった', ['src.c7-r2-24', 'src.c7-r2-25'])
edge('con.reasoning-models', 'con.ai-energy-demand', 'causes', 'theory', '使うときに多くの計算を使う方式は、利用時の電力需要を増やす方向に働く', ['src.c7-r2-24', 'src.c7-r2-30'])
edge('con.compute-concentration', 'con.ai-energy-demand', 'causes', 'theory', '計算資源の拡大がデータセンターの電力需要の急増をもたらした', ['src.c7-r2-21'])
edge('con.chip-export-controls', 'con.reasoning-models', 'raises', 'theory', '輸出規制の下で学習した DeepSeek-R1 が、計算資源の制約下でも効率化で追いつけるかという問いを生んだ', ['src.c7-r2-26', 'src.c7-r3-36'])
edge('con.semiconductor', 'con.chip-export-controls', 'raises', 'fact', '先端半導体が安全保障の対象になった', ['src.c7-r3-36'])
edge('con.understanding-debate', 'q.what-is-intelligence', 'addresses', 'debate', '「理解」の論争は、知能とは何かという問いへの一つの取り組み', ['src.c7-r3-07', 'src.c7-r3-09'])
edge('evt.turing-1950', 'con.understanding-debate', 'raises', 'debate', '模倣ゲームに合格することが思考・理解の十分条件かという問い', ['src.c7-r3-05'])
edge('con.hallucination', 'con.understanding-debate', 'supports', 'debate', 'もっともらしい誤りは、出力の真偽への「無関心」を示すとして理解の否定側の論拠にされる', ['src.c7-c-14-b'])
edge('con.ai-copyright', 'con.big-data', 'raises', 'debate', '学習データの利用がフェアユース・30条の4などで許されるかという問い', ['src.c7-r3-28', 'src.c7-r3-32'])
edge('evt.chatgpt', 'con.ai-regulation', 'causes', 'theory', '生成AIの急速な普及が、汎用AIモデルや生成物の表示を扱う規制を促した', ['src.c7-r3-25', 'src.c7-r3-20'])
edge('con.postwar-institutions', 'con.ai-regulation', 'analogous', 'theory', '国連の科学パネルとグローバル対話は、IPCC に似た「科学的評価」と「政策対話」を分ける設計', ['src.c7-r3-27'])
edge('evt.electrification', 'q.ai-vs-past-revolutions', 'analogous', 'debate', '電化では生産性に効くまで数十年かかった。生成AIでも同じ遅れが起きるかは論争', ['src.david1990', 'src.c7-r3-17'])
edge('con.rlhf', 'q.ai-society', 'raises', 'fact', '調整を支える評価・ラベル付けの労働の条件が問題になった', ['src.c7-r3-33', 'src.c7-r3-35'])
edge('con.disciplinary-evidence', 'q.why-genai-2020s', 'applies', 'theory', '成立条件を、技術・経済・法・労働の別々の証拠で確かめる必要がある', ['src.c7-r1-02', 'src.c7-r1-04'])


# ---- あなたのメモの確認（notes_check.md で「確認済み」のもの） ---------------------------
for line in open(R + 'content/cycles/0007/notes_check.md'):
    m = re.match(r'\| (trm\.[a-z0-9-]+) \| [^|]+ \| 確認済み', line)
    if m:
        ids[m.group(1)]['verification'] = {'status': 'verified', 'date': D, 'by': 'verifier（あなたのメモの確認）'}

# ---- 理解レイヤー（提示済みにするだけ。レベルは変えない） -----------------------------
lesson_nodes = []
for vol in ('lesson_a.md', 'lesson_b.md'):
    fm = open(R + 'content/cycles/0007/' + vol).read().split('---')[1]
    lesson_nodes += re.search(r'nodes: \[(.*?)\]', fm).group(1).split(', ')
for i in lesson_nodes:
    assert i in ids, i
    u = U['nodes'].setdefault(i, {'level': 0, 'status': 'unseen', 'history': [], 'next_review': None, 'recheck': False})
    if u['status'] == 'unseen': u['status'] = 'presented'

# ---- カリキュラム -----------------------------------------------------------------
for p in C:
    for s in p['sessions']:
        if s['id'] == SES:
            s['status'] = 'presented'; s['nodes'] = sorted(set(lesson_nodes))
            s['lessons'] = ['output/lessons/L0007a_P01-S07.pdf', 'output/lessons/L0007b_P01-S07.pdf']

json.dump(N, open(R + 'data/graph/nodes.json', 'w'), ensure_ascii=False, indent=1)
json.dump(E, open(R + 'data/graph/edges.json', 'w'), ensure_ascii=False, indent=1)
json.dump(S, open(R + 'data/sources.json', 'w'), ensure_ascii=False, indent=1)
json.dump(U, open(R + 'data/understanding.json', 'w'), ensure_ascii=False, indent=1)
json.dump(C, open(R + 'data/curriculum.json', 'w'), ensure_ascii=False, indent=1)
print('nodes', len(N), 'edges', len(E), 'sources', len(S))
