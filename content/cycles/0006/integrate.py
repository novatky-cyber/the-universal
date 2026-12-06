# サイクル0006 地図の統合（Cartographer）。確認済み・修正済みの主張のみを反映する。
# 入力：/tmp/claude-0/c6/src_map2.json（research の出典を整理したもの。検証役が実在と内容を照合した主張の出典）
import json, re, sys
R = '/home/claude/the-universal/'
# 統合前の状態（用語の取り込み後）から毎回作り直す（何度実行しても同じ結果）
P = '/tmp/claude-0/c6/pre/'
N = json.load(open(P + 'nodes.json')); E = json.load(open(P + 'edges.json'))
S = json.load(open(P + 'sources.json')); U = json.load(open(P + 'understanding.json'))
C = json.load(open(P + 'curriculum.json'))
MV = '1.6'; D = '2026-12-06'; BY = 'verifier（L0006の主張照合）'
ids = {n['id']: n for n in N}; sids = {s['id'] for s in S}
SM = json.load(open(sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/c6/src_map2.json'))

# ---- sources ----------------------------------------------------------------
def kind(d):
    p = (d.get('publisher', '') + ' ' + d.get('title', '')).lower()
    if any(k in p for k in ['stanford encyclopedia', 'britannica', 'encyclopedia', 'lexikon', 'our world in data']): return 'reference'
    if any(k in p for k in ['review', '書評', 'lrb', 'london review', 'commentary']): return 'review'
    if any(k in p for k in ['times', 'news', 'al jazeera', 'national', 'unn', 'rio', 'new era', 'radio', 'foreign policy', 'war on the rocks', 'chronicle', 'japan times']) and 'archives' not in p: return 'news'
    if any(k in p for k in ['department of', 'office of the historian', 'united nations', 'un ', 'imf', 'world bank', 'itu', 'oecd', '内閣府', '経済企画庁', '外務省', '厚生労働省', '総務省', '国立', '広島市', '長崎市', '防衛', 'gov.uk', 'foreign and commonwealth', 'council of the eu', 'european parliament', 'library of congress', 'museum', 'cern', 'nobel', 'national archives', 'federal reserve', 'labor statistics', 'diplomatie', 'environment', '環境省', 'reserve bank', 'social security', 'cepal', 'eclac', 'national security archive', 'holocaust', 'yad vashem']): return 'agency'
    if any(k in p for k in ['press', 'oxford', 'cambridge', 'princeton']): return 'textbook'
    return 'primary'

EXTRA = {
    'src.hiroshima-city-1-2km': dict(title='原爆被害の概要（爆心地からの距離と死亡の割合）', author='広島市', publisher='広島市', year=2026,
                                     url='https://www.city.hiroshima.lg.jp/atomicbomb-peace/fukko/1026918/1020948.html'),
    'src.dewitt2010-ssa': dict(title='The Decision to Exclude Agricultural and Domestic Workers from the 1935 Social Security Act', author='Larry DeWitt',
                               publisher='U.S. Social Security Administration, Social Security Bulletin 70(4)', year=2010,
                               url='https://www.ssa.gov/policy/docs/ssb/v70n4/v70n4p49.html'),
}
allsrc = dict(SM['sources']); allsrc.update({k: dict(v, id=k) for k, v in EXTRA.items()})

def reg(sid):
    if sid in sids: return
    d = allsrc[sid]
    url = d.get('url') or ''
    if not re.match(r'^https?://\S+$', url): url = ''
    S.append(dict(id=sid, title=d['title'], author=d.get('author') or '', publisher=d.get('publisher') or '', year=d.get('year'),
                  url=url, kind=kind(d), existence='verified', checked_at=D,
                  note='サイクル0006 の Researcher が提示し、Verifier が実在と内容を照合（L0006の主張照合）。'))
    sids.add(sid)

def need(ss):
    for s in ss:
        if s not in sids: reg(s)
    return ss

# 教材で引用した出典もすべて登録する
for vol in ('lesson_a.md', 'lesson_b.md'):
    try: txt = open(R + 'content/cycles/0006/' + vol).read()
    except FileNotFoundError: continue
    for m in sorted(set(re.findall(r'\[\[src:([a-z0-9-]+)\]\]', txt))):
        sid = 'src.' + m
        if sid not in sids:
            if sid not in allsrc: print('UNKNOWN SOURCE', sid); continue
            reg(sid)

# ---- helpers ----------------------------------------------------------------
def ver(): return {"status": "verified", "date": D, "by": BY}
def T(s, e, label, unc=None):
    t = {"start_ya": 2026 - s, "end_ya": (2026 - e) if e is not None else None, "label": label}
    if unc: t['uncertainty'] = unc
    return t
def upd(i, change, reason, **kw):
    n = ids[i]; n.update(kw); n['verification'] = ver(); need(n['sources'])
    if 'P01-S06' not in n.setdefault('curriculum', []): n['curriculum'].append('P01-S06')
    n.setdefault('history', []).append({"map_version": MV, "change": change, "reason": reason})
def add(i, typ, ja, en, summary, domains, level, parent, time, epi, conf, sources, target=2, persp=None):
    if i in ids: raise SystemExit('dup ' + i)
    n = dict(id=i, type=typ, title={"ja": ja, "en": en}, summary=summary, domains=domains, level=level, parent=parent, time=time,
             epistemic=epi, confidence=conf, sources=need(sources), verification=ver(), target_level=target, curriculum=["P01-S06"],
             history=[{"map_version": MV, "change": "作成", "reason": "サイクル0006（L0006 20世紀と現代）の確認済みの主張から"}])
    if persp: n['perspectives'] = persp
    N.append(n); ids[i] = n

# ---- 既存ノードの訂正・深化 ----------------------------------------------------
upd('evt.world-wars', '訂正（中）：ラベルを「事実」から「論争」に。アジアの起点（1931・1937年）と大量殺戮を加え、「全体主義」を論争のある概念として扱う',
    '原因の説明は学説が分かれ、「全体主義」は定義が論争的。アジアの戦争の起点が抜けていた（品質基準3。Mombauer、Mitter 2013、防衛研究所 2019）',
    title={"ja": "二つの世界大戦と破局の時代", "en": "The world wars and the age of catastrophe"},
    summary='1914〜1945年（東アジアでは1931年の満州事変から）、二つの世界大戦・ロシア革命・大恐慌・ファシズムと独裁・ジェノサイドが続いた時代。開戦の責任と原因は学説が分かれ（フィッシャー論争、クラーク）、大恐慌の深さは金本位制の伝播と政策の縛りで説明されることが多い。第二次世界大戦の死者は3500万〜6000万人と推計に幅がある。「全体主義」「ファシズム」は定義が論争的な概念である。',
    time=T(1914, 1945, '1914〜1945年（東アジアは1931年から）'), epistemic='debate', confidence='high',
    sources=['src.jwh1997-hobsbawm-review', 'src.mombauer-openlearn-ww1-origins', 'src.eichengreen1992-golden-fetters', 'src.britannica-ww2-deaths-qa', 'src.nids-shoji2019', 'src.mitter2013-oxford', 'src.vollnhals2006-bpb'])
upd('evt.cold-war', '訂正（中）：ラベルを「事実」から「論争」に。国際機関と脱植民地化を別のノードに分け、第三世界の「熱い」戦争を加える',
    '起源の解釈は正統派・修正派・ポスト修正派で分かれる（Cambridge 2014）。脱植民地化を冷戦の一部として一つにまとめていた',
    title={"ja": "冷戦", "en": "The Cold War"},
    summary='第二次世界大戦後から1991年まで続いた米ソの陣営の対立。米ソの直接の大戦争はなかったが、核軍拡と、朝鮮・ベトナム・コンゴ・インドネシアなど第三世界での戦争・介入・虐殺を伴った。起源の解釈は正統派（ソ連の膨張）・修正派（米国の膨張）・ポスト修正派に分かれ、ソ連文書の公開後も総合は生まれていない。ヨーロッパから見れば「長い平和」、第三世界から見れば「熱い戦争」の時代だった（ウェスタッド）。',
    time=T(1947, 1991, '1947年頃〜1991年', '始まりは1945〜47年で諸説'), epistemic='debate', confidence='high',
    sources=['src.cup2014-coldwar-historiography', 'src.westad2005-global-cold-war', 'src.young2006-westad-review', 'src.loc-marshall-plan', 'src.state-history-korean-war', 'src.state-history-cuban-missile', 'src.nsarchive2017-indonesia'])
upd('evt.globalization', '訂正（中）：始まりを「1991年以降」から、19世紀の第一の波と1945年以降の第二の波に。格差の論争を別ノードに',
    '貿易開放度は19世紀に第一の波、戦後に第二の波（OWID、O\'Rourke & Williamson 2000）',
    title={"ja": "グローバル化の二つの波と冷戦後の秩序", "en": "Two waves of globalization and the post-Cold War order"},
    summary='グローバル化は一直線ではない。商品価格の収束で測ると19世紀に大きな「爆発」があり（第一の波）、第一次世界大戦と戦間期に後退し、第二次世界大戦後に第二の波が始まって、貿易は世界の生産の50%を超えた。1991年の冷戦の終わりは、自由民主主義の最終的な勝利と読まれたこともあるが（フクヤマ）、その読み方は今日では強く批判されている。',
    time=T(1945, None, '1945年〜（第一の波は19世紀）'), epistemic='theory', confidence='medium',
    sources=['src.owid-trade', 'src.orourke-williamson2000', 'src.suri2026-fp-fukuyama'])
upd('evt.digital-revolution', '訂正（中）：年代を「1970〜2000年代」から「1947年〜現在」に。出典を登録',
    'トランジスタ1947、集積回路1958〜59、ARPANET1969、WWW1989〜93（Computer History Museum、Internet Society、CERN）',
    title={"ja": "デジタル革命：半導体・コンピューター・インターネット", "en": "Digital revolution"},
    summary='1947年のトランジスタから、集積回路（1958〜59）、マイクロプロセッサ（1971）、ARPANET（1969）とTCP/IP（1983）、ウェブ（1989〜93）、スマートフォン（2007）へと続く情報技術の変化。研究資金・標準化・商用化という制度の中で形を取った。2026年にインターネットを使う人は世界人口の76%で、高所得国93%・低所得国32%と差が大きい。',
    time=T(1947, None, '1947年〜現在'), epistemic='fact', confidence='high',
    sources=['src.chm-silicon-engine', 'src.isoc-brief-history', 'src.cern-short-history-web', 'src.itu-ff2026'])
upd('thm.modernity', '深化：20世紀の時代区分（短い20世紀）とその批判の出典を登録', 'Hobsbawm 1994 の書評（JWH 1997）',
    sources=ids['thm.modernity']['sources'] + ['src.jwh1997-hobsbawm-review'])
upd('thm.state-order', '深化：国連憲章（拒否権・事務総長の任命）の出典を登録', '国連憲章（第23・27・97・108条）',
    sources=ids['thm.state-order']['sources'] + ['src.un-charter'])

# ---- 新規ノード（20） ------------------------------------------------------------
add('evt.wwi', 'event', '第一次世界大戦', 'First World War',
    '1914〜1918年。開戦の責任は、ドイツの意図を重視するフィッシャーから、同盟ブロックの硬直とバルカンの連鎖を描くクラークまで学説が分かれる。国家が生産・労働・物価・情報を管理する総力戦となり、軍人の死者は約850万人、民間人は約1300万人（1918年のインフルエンザの死を含む大まかな推計）。英領インドの約140万人、中国人労働者約14万人以上も動員され、オスマン帝国ではアルメニア人のジェノサイドが起きた。',
    ['D07', 'D06'], 3, 'evt.world-wars', T(1914, 1918, '1914〜1918年'), 'debate', 'high',
    ['src.mombauer-openlearn-ww1-origins', 'src.purdue2012-sleepwalkers-review', 'src.britannica-20c-ir-mobilization', 'src.britannica-ww1-casualties', 'src.nam-indian-army-ww1', 'src.calvo-bao2015-clc', 'src.ushmm-armenian-genocide'],
    persp=[{"label": "ドイツの意図（フィッシャー）", "view": "ドイツが主な責任を負い、意図的に戦争を始めた。", "sources": ["src.mombauer-openlearn-ww1-origins"]},
           {"label": "連鎖と夢遊病（クラーク）", "view": "同盟ブロックの硬直とバルカンのナショナリズムの中で、ばらばらの意思決定が連鎖した。一国の犯人探しを退ける。", "sources": ["src.purdue2012-sleepwalkers-review"]}])
add('evt.russian-revolution', 'event', 'ロシア革命とソ連の成立', 'Russian Revolution and the formation of the USSR',
    '1917年2月（新暦3月）の革命で帝政が倒れ、10月（新暦11月）にボリシェヴィキが権力を握った。憲法制定議会選挙で約24%にとどまったボリシェヴィキは1918年1月に議会を閉鎖し、他党を禁じた。ソ連は1922年12月30日に四つの共和国の宣言と連邦条約で成立し、条約は各共和国の離脱の自由を定めた。',
    ['D06', 'D07'], 3, 'evt.world-wars', T(1917, 1922, '1917〜1922年'), 'fact', 'high',
    ['src.britannica-russian-revolution', 'src.britannica-soviet-lenin', 'src.msu-seventeen-moments-1922'])
add('evt.great-depression', 'event', '大恐慌と金本位制', 'Great Depression and the gold standard',
    '1929年に始まった世界的な不況。有力な説明では、第一次世界大戦後の金本位制が米国の衝撃を各国に伝えて増幅し、銀行危機を止める政策を縛り、金本位制を離れた国から回復した（アイケングリーン）。米国では1930〜33年に貨幣量が30%近く減った。キンドルバーガーは「安定させる国」の不在を重視した。米独の失業率は約25%に達し、恐慌とナチの台頭の関係は投票行動の研究で論じられている。',
    ['D05', 'D06'], 3, 'evt.world-wars', T(1929, 1939, '1929〜1930年代'), 'theory', 'high',
    ['src.eichengreen1992-golden-fetters', 'src.eichengreen-sachs1985', 'src.fedhistory-great-depression', 'src.bernanke1995', 'src.eichengreen-delong2012-kindleberger', 'src.mathy2026-mlr', 'src.ghdi-depression-germany', 'src.gordon2008-economics-ww2', 'src.king2008-hitler-voting'])
add('con.fascism-totalitarianism', 'concept', 'ファシズムと全体主義：概念と論争', 'Fascism and totalitarianism',
    '「全体主義」は1920年代のイタリアで生まれた語で、フリードリヒとブレジンスキーの特徴の一覧（公式イデオロギー、単一政党、テロル、メディアと武器の独占、経済の中央統制）やアーレントの理論で知られるが、静的すぎる・協力や内部の混乱が見えないと批判され、ソ連研究では全体主義学派と修正派が対立した。ファシズムにも広く受け入れられた定義はなく、1930年代の日本をファシズムと呼ぶかも論争がある。',
    ['D06', 'D08'], 3, 'evt.world-wars', T(1922, 1953, '1920年代〜1950年代'), 'debate', 'high',
    ['src.vollnhals2006-bpb', 'src.britannica-totalitarianism-summary', 'src.sep-arendt', 'src.britannica-fascism-characteristics', 'src.crex-what-is-fascism', 'src.wilson1968-japanese-fascism', 'src.markevich2021-famine', 'src.hahn1998-hoover-terror', 'src.chronicle2004-coldwar'])
add('evt.wwii', 'event', '第二次世界大戦とアジア・太平洋戦争', 'Second World War and the Asia-Pacific War',
    'ヨーロッパでは1939〜1945年、東アジアでは1937年（満州事変からは1931年）〜1945年。死者は3500万〜6000万人と推計に幅があり、ソ連は人口収支法で2600万〜2700万人、日本は約310万人。南京事件、慰安婦、ベンガル飢饉（1943）、植民地兵の扱いなど、戦場の外と勝者の側の植民地の経験も含む。呼び方（大東亜戦争・太平洋戦争・十五年戦争・アジア太平洋戦争）は範囲の見方と結びついて分かれている。',
    ['D07', 'D06'], 3, 'evt.world-wars', T(1937, 1945, '1937〜1945年（欧州は1939年から）', '起点は1931・1937・1939・1941年と見方で異なる'), 'fact', 'high',
    ['src.britannica-ww2-deaths-qa', 'src.nww2m-deaths', 'src.harrison2017-soviet-war-dead', 'src.britannica-mukden', 'src.britannica-sino-japanese-war', 'src.nids-shoji2019', 'src.mitter2013-oxford', 'src.mofa-jc-history-2010', 'src.mofa-history-qa', 'src.mofa-kono-1993', 'src.mhlw-2022-ikotsu', 'src.aljazeera2019-bengal', 'src.aljazeera2024-thiaroye'],
    persp=[{"label": "中国から見た大戦", "view": "アジアの大戦は1937年から数えるべきで、日本が中国を屈服させられなかったことがアジアの戦争の中心的な要因だった（ミッター）。", "sources": ["src.mitter2013-oxford"]},
           {"label": "記憶の三つの語り", "view": "日本の戦争の記憶は「戦死した英雄」「悲劇の被害者」「加害者」の三つの語りに分かれる（橋本明子）。", "sources": ["src.seaton2018-long-defeat"]}])
add('evt.holocaust', 'event', 'ホロコーストとジェノサイドの概念', 'The Holocaust and the concept of genocide',
    'ナチ・ドイツとその協力者によるヨーロッパのユダヤ人の組織的な殺害。犠牲者は約600万人（USHMM。絶滅収容所で約270万人、大量射殺で約200万人など）で、ロマ、障害者、ソ連軍捕虜、ポーランド人なども迫害された。決定の過程は意図派と機能派の論争を経て総合に向かった。レムキンが1944年に作った「ジェノサイド」の語は、1948年のジェノサイド条約になったが、その定義の狭さは批判されている。',
    ['D07', 'D08'], 3, 'evt.world-wars', T(1941, 1945, '1941〜1945年（迫害は1933年から）'), 'fact', 'high',
    ['src.ushmm-victim-numbers', 'src.yadvashem-mommsen-1997', 'src.ushmm-lemkin', 'src.schabas2008-un-avl-genocide', 'src.lawson-bloodlands-review', 'src.gerwarth-malinowski2009'])
add('evt.nuclear-weapons', 'event', '原子爆弾と核抑止', 'Atomic bombs and nuclear deterrence',
    '米国のマンハッタン計画（1942〜、最盛期13万人、約22億ドル）で開発され、1945年8月6日に広島、9日に長崎に投下された。広島では1945年末までに約14万人、長崎では73,884人が死亡したと推定される。投下が必要だったか、ソ連参戦との比重、道徳的に正当化できるかは論争が続く。戦後の大国間の平和を核抑止に帰す通説にも、核兵器は本質的に無関係だったという異論（ミュラー）がある。',
    ['D06', 'D04'], 3, 'evt.world-wars', T(1942, 1945, '1942〜1945年（核の時代は現在まで）'), 'debate', 'high',
    ['src.doe-manhattan-project', 'src.hiroshima-city-faq', 'src.hiroshima-city-1-2km', 'src.nagasaki-city-damage', 'src.nsarchive-ebb162', 'src.walker2005-newman-review', 'src.mueller1988'])
add('con.postwar-institutions', 'concept', '国際連盟・国際連合・ブレトンウッズ体制', 'League of Nations, United Nations and Bretton Woods',
    '国際連盟（1920）は米国の不参加で弱まった。国連（1945）は連合国の同盟から作られ、憲章は常任理事国の拒否権（第27条3項）とその改正への拒否（第108条）を書き込み、事務総長は安保理の勧告で総会が任命する（第97条）。ブレトンウッズ会議（1944）はIMFと世界銀行を作り、GATTが貿易を律した（1995年にWTO）。理想と大国の妥協から作られ、新独立国によって作り変えられていった。',
    ['D06', 'D05'], 3, 'thm.state-order', T(1944, None, '1944〜1945年〜現在'), 'fact', 'high',
    ['src.state-history-league', 'src.state-history-un1945', 'src.un-charter', 'src.fp2010-mazower', 'src.scr-veto', 'src.ungeneva2022-veto-initiative', 'src.state-history-bretton-woods', 'src.imf-timeline', 'src.imf-quotas', 'src.uwaterloo2014-helleiner', 'src.consilium-schuman', 'src.europarl-maastricht'])
add('con.human-rights', 'concept', '世界人権宣言と国際人権', 'Universal Declaration and international human rights',
    '世界人権宣言は1948年12月10日に国連総会で採択された（反対なし、8か国棄権）。法的拘束力はないが、1966年の二つの国際人権規約につながった。起草には中国・レバノン・チリ・インドなど多様な地域の人々が加わった。人権が運動・外交の言葉として力を持ったのは1970年代だとする説（モイン）と、それ以前の系譜を重視する批判がある。',
    ['D06', 'D08'], 3, 'thm.state-order', T(1948, None, '1948年〜'), 'fact', 'high',
    ['src.un-udhr-history', 'src.britannica-udhr', 'src.dhl-udhr-drafting', 'src.un-udhr-women', 'src.bass2010-moyn'])
add('evt.decolonization', 'event', '脱植民地化', 'Decolonization',
    '第二次世界大戦後、アジア・アフリカの植民地が独立した過程。分離と大量の移動を伴った型（英領インド1947。死者の推計は20万〜150万人と幅が大きい）、戦争になった型（インドネシア、アルジェリア、ケニア）、交渉が中心の型（1960年「アフリカの年」）がある。国連総会決議1514（1960）が独立を権利とし、バンドン会議（1955）と非同盟運動（1961）は大国の陣営に属さない立場を打ち出した。',
    ['D06', 'D07'], 3, 'thm.state-order', T(1945, 1975, '1945年〜1970年代'), 'fact', 'high',
    ['src.wpf-india-partition', 'src.leiden2022-indonesia', 'src.britannica-algerian-war', 'src.govuk2013-maumau', 'src.africarenewal-wind-of-change', 'src.un-res1514', 'src.worldjpn-bandung1955', 'src.britannica-nonaligned-movement', 'src.acharya2014-norm-makers', 'src.getachew2019'],
    persp=[{"label": "世界を作り直す試み", "view": "反植民地の指導者たちは国民国家を作るだけでなく、平等な世界秩序そのものを作り直そうとした（ゲタチュウ）。", "sources": ["src.getachew2019"]}])
add('evt.chinese-revolution', 'event', '中国革命と毛沢東期', 'Chinese Revolution and the Mao era',
    '1949年10月1日、毛沢東が中華人民共和国の成立を宣言した。大躍進（1958〜62）に伴う飢饉の超過死亡は、専門家の推計で1800万〜3250万人、より高い推計もあり、原因は政策（過大な穀物の徴発と軌道修正の失敗）にあるとされる。同じ時期に平均寿命は記録に残る最速級の伸びを示し、その基盤に就学と公衆衛生の拡大があったとする研究もある。',
    ['D06', 'D07'], 3, 'evt.cold-war', T(1949, 1976, '1949〜1976年'), 'debate', 'high',
    ['src.state-history-chinese-rev', 'src.ograda2011-great-leap', 'src.scott2012-lrb-tombstone', 'src.babiarz2015'])
add('evt.end-of-cold-war', 'event', '冷戦の終わりとソ連の解体', 'End of the Cold War and the Soviet collapse',
    '1989年11月にベルリンの壁が崩れ、東欧の共産党支配が倒れ、1991年12月25日にゴルバチョフが辞任してソ連は解体した。原因は、レーガンの圧力、米ソ首脳の信頼、ゴルバチョフの新思考、ドイツ問題、対外債務、市民運動と人権ネットワーク、偶然などで説明が分かれ、「1989年に決まった結末はなかった」とされる。',
    ['D06', 'D07'], 3, 'evt.cold-war', T(1989, 1991, '1989〜1991年'), 'debate', 'high',
    ['src.state-history-soviet-collapse', 'src.kalinovsky2018'])
add('evt.japan-postwar', 'event', '日本の占領改革と高度経済成長', 'Occupation reforms and high-speed growth in Japan',
    '占領期（1945〜52）に農地改革（自作地が約60%から約90%へ）・財閥解体・労働改革・日本国憲法（1947年施行）が行われ、1947年末ごろから復興優先の「逆コース」に転じた。実質成長率は1956〜73年度に年平均約9.1%。原因は発展指向型国家（通産省）説、市場重視説、基礎条件を重視する世界銀行の見方、朝鮮特需など国際環境を重視する見方で分かれる。水俣病などの公害を伴った。',
    ['D05', 'D07', 'D06'], 3, 'thm.modernity', T(1945, 1973, '1945〜1973年'), 'fact', 'high',
    ['src.state-japan-reconstruction', 'src.archives-nochi-kaikaku', 'src.ndl-kenpo', 'src.cao-sna-longterm', 'src.econlib-myth-miti', 'src.wb1993-east-asian-miracle', 'src.epa1954-whitepaper', 'src.broadberry-fukao-settsu', 'src.nimd-minamata'],
    persp=[{"label": "発展指向型国家", "view": "通産省の産業政策が成長を導いた（ジョンソン 1982）。", "sources": ["src.econlib-myth-miti"]},
           {"label": "冷戦の産物", "view": "朝鮮戦争の特需が外貨を支え、輸入超過を続けることを可能にした（1954年の経済白書）。", "sources": ["src.epa1954-whitepaper"]}])
add('con.welfare-state', 'concept', '黄金時代・福祉国家と1970年代の転換', 'The golden age, welfare states and the 1970s turn',
    '1950〜73年、世界の一人あたりGDPは年3%近く伸びた（マディソン）が、1974〜89年に加速したのはアジアだけだった。福祉国家はベヴァリッジ報告（1942）などから広がり、エスピン＝アンデルセンは三つの型に分けたが、ジェンダー・南欧・東アジア・人種の線引き（米国の社会保障の職種除外など）が批判されている。1971年の金・ドル交換停止、1973・79年の石油危機とスタグフレーションを経て、新自由主義的な政策が広がり、南の国は債務危機（中南米の「失われた10年」）に入った。',
    ['D05', 'D06'], 3, 'thm.economy', T(1945, 1990, '1945年〜1980年代'), 'theory', 'medium',
    ['src.maddison2001-oecd', 'src.rba-rdp9507', 'src.vonyo2008', 'src.tna-beveridge', 'src.eikemo-bambra2008', 'src.dewitt2010-ssa', 'src.katznelson2005', 'src.hlb-gastarbeiter', 'src.state-nixon-shock', 'src.state-oil-embargo', 'src.frb-great-inflation', 'src.canenc-neoliberalism', 'src.imf-ostry2016', 'src.cepal-1980s'])
add('evt.china-reform', 'event', '中国の改革開放', 'China\'s reform and opening-up',
    '1978年から、農家生産請負制・郷鎮企業・経済特区（1980）・二重価格制・地域で試してから広げる漸進主義で進んだ改革。世界銀行と中国政府の報告（2022）では、40年で約8億人（1日1.90ドル、2011年PPP）が極度の貧困から抜け、世界の削減の約4分の3を占めた。毛沢東期の保健・教育の基盤や、格差・環境の問題とあわせて評価する必要がある。',
    ['D05', 'D06'], 3, 'evt.globalization', T(1978, None, '1978年〜'), 'fact', 'high',
    ['src.wb-hofman2018', 'src.wb-china-poverty2022', 'src.babiarz2015'])
add('con.global-inequality', 'concept', '世界の格差と貧困の測り方', 'Global inequality and poverty measurement',
    '1988〜2008年の世界の所得の伸びは「エレファント・カーブ」を描き（ラクナー＝ミラノヴィッチ）、その形は国の構成や中国の扱いに左右されると批判された。世界の格差のうち国家間の部分は1980年の55%超から2020年の約30%に下がり、格差の主な源は国内に移った。極度の貧困の割合は1950年の約60%から2025年の約10%に下がったが、貧困線（2025年に1日3.00ドルへ改定）の選び方で人数の印象は大きく変わる。',
    ['D05', 'D10'], 3, 'evt.globalization', T(1980, None, '1980年代〜現在'), 'debate', 'high',
    ['src.lakner-milanovic2016', 'src.corlett2016', 'src.kharas-seidel2018', 'src.wir2022-ch2', 'src.wb-povlines2025', 'src.wb-pov-update-2026-09', 'src.wb-lakner-baah2026', 'src.hickel2019'])
add('con.great-acceleration', 'concept', '大加速と人新世の議論', 'The Great Acceleration and the Anthropocene debate',
    '1950年頃から、人口・GDP・エネルギー・肥料などの人間活動の指標と、CO₂濃度・地表温度などの地球システムの指標がそろって急上昇した（ステフェンら 2015）。影響の多くは豊かな国の消費による。人新世を正式な地質年代とする提案（始まり1952年）は2024年3月に国際地質科学連合の小委員会で否決された。「人類」を主語にする語りが内部の不平等を隠すという批判もある。',
    ['D10', 'D03'], 3, 'thm.modernity', T(1950, None, '1950年頃〜'), 'theory', 'high',
    ['src.steffen2015', 'src.smithsonian-anthropocene2024', 'src.malm-hornborg2014'])
add('con.demographic-transition', 'concept', '人口転換・寿命の延び・緑の革命', 'Demographic transition, longevity and the Green Revolution',
    '死亡率が先に下がり出生率が遅れて下がる人口転換により、世界の合計特殊出生率は1960年代の約5から2024年の2.25に下がった。世界の平均寿命は1900年の約32歳（推計）から2023年の約73歳に延びた。短稈小麦などの高収量品種による緑の革命で途上国の穀物生産は50年でおよそ3倍になったが、水・土壌・単作化・アフリカでの普及の遅れなどの限界が指摘されている。',
    ['D10', 'D03'], 3, 'thm.modernity', T(1950, None, '20世紀後半〜'), 'theory', 'high',
    ['src.owid-demographic-transition', 'src.owid-life-expectancy', 'src.nobel-borlaug1970', 'src.pingali2012'])
add('evt.integrated-circuit', 'event', 'トランジスタ・集積回路とムーアの法則', 'Transistor, integrated circuit and Moore\'s law',
    '1947年12月にベル研究所でトランジスタによる増幅が実現し、1958年にキルビー、1959年にノイスが集積回路を作り、1971年にマイクロプロセッサが登場した。ムーアは1965年に1チップの部品数が毎年倍になると予測し、1975年に2年ごとに改めた。「ムーアの法則」は自然法則ではなく、業界が目標として追いかけた経験則である。',
    ['D04', 'D02'], 3, 'evt.digital-revolution', T(1947, 1975, '1947〜1975年'), 'fact', 'high',
    ['src.chm-silicon-engine', 'src.chm-moore1965'])
add('evt.internet', 'event', 'インターネットとウェブ', 'The Internet and the World Wide Web',
    '1969年にARPANETが始まり、1983年1月1日にTCP/IPへ切り替わり、1995年に基幹網が商用に移った。1989年にCERNのバーナーズ＝リーがウェブを提案し、1993年にソフトウェアが無償で公開された。ARPANETが核戦争に耐えるために作られたという話は当事者が「誤った噂」と否定している。2026年の利用者は世界人口の76%（約63億人）。',
    ['D04', 'D10'], 3, 'evt.digital-revolution', T(1969, None, '1969年〜'), 'fact', 'high',
    ['src.isoc-brief-history', 'src.chm-pouzin', 'src.cern-short-history-web', 'src.apple-iphone2007', 'src.itu-ff2026'])

# ---- エッジ ---------------------------------------------------------------------
nxt = max(int(e['id'].split('.')[1]) for e in E) + 1
def edge(a, b, typ, epi, note, srcs):
    global nxt
    assert a in ids and b in ids, (a, b)
    E.append(dict(id='e.%04d' % nxt, **{'from': a, 'to': b}, type=typ, epistemic=epi, note=note, sources=need(srcs))); nxt += 1
edge('con.nationalism', 'evt.wwi', 'causes', 'debate', 'バルカンとセルビアのナショナリズムが同盟ブロックの硬直と結びつき、暗殺が連鎖反応を起こした（クラーク。比重は論争）', ['src.purdue2012-sleepwalkers-review'])
edge('evt.wwi', 'evt.russian-revolution', 'causes', 'theory', '拙い戦争指導が帝政の崩壊の原因の一つに挙げられる', ['src.britannica-russian-revolution'])
edge('evt.wwi', 'evt.great-depression', 'enables', 'theory', '大戦が金本位制を支えた信認と国際協力を壊した（アイケングリーン）', ['src.eichengreen1992-golden-fetters'])
edge('evt.great-depression', 'con.fascism-totalitarianism', 'enables', 'debate', '恐慌で打撃を受けた有権者の一部がナチスに向かった（ふつうの経済投票。キングら 2008）', ['src.king2008-hitler-voting'])
edge('evt.imperialism', 'con.fascism-totalitarianism', 'enables', 'debate', '帝国主義と人種主義が全体主義の地ならしをした（アーレント）。植民地の暴力とナチの暴力の連続性は論争中', ['src.sep-arendt', 'src.gerwarth-malinowski2009'])
edge('evt.wwi', 'evt.decolonization', 'enables', 'theory', '「民族自決」の言葉が1919年に植民地の運動を一斉に刺激した（マネラの「ウィルソンの瞬間」）', ['src.manela2009-march-first'])
edge('evt.wwii', 'con.postwar-institutions', 'causes', 'fact', '国連は戦時の連合国の同盟から作られた', ['src.state-history-un1945'])
edge('evt.holocaust', 'con.human-rights', 'enables', 'theory', 'レムキンの「ジェノサイド」の語と1948年のジェノサイド条約は、この経験から生まれた', ['src.ushmm-lemkin', 'src.schabas2008-un-avl-genocide'])
edge('con.postwar-institutions', 'evt.decolonization', 'enables', 'debate', '国連は創設者の意図を超えて脱植民地化の場になった（マゾワー）。決議1514（1960）', ['src.fp2010-mazower', 'src.un-res1514'])
edge('evt.imperialism', 'evt.decolonization', 'precedes', 'fact', '19世紀の植民地支配が、20世紀後半の独立の前提になった', ['src.un-res1514'])
edge('evt.nuclear-weapons', 'evt.cold-war', 'enables', 'debate', '核抑止が大国間の直接の戦争を防いだとする通説と、核兵器は本質的に無関係だったとする異論（ミュラー）', ['src.mueller1988'])
edge('evt.cold-war', 'evt.japan-postwar', 'enables', 'theory', '冷戦下の逆コースと朝鮮戦争の特需が日本の復興を助けた', ['src.state-japan-reconstruction', 'src.epa1954-whitepaper'])
edge('evt.chinese-revolution', 'evt.china-reform', 'enables', 'debate', '毛沢東期の就学と公衆衛生の拡大が、改革期の成長の基盤になったとする見方（比重は論争）', ['src.babiarz2015'])
edge('evt.china-reform', 'con.global-inequality', 'causes', 'theory', '中国が世界の極度の貧困の削減の約4分の3を占め、国家間の格差の縮小に大きく寄与した', ['src.wb-china-poverty2022', 'src.lakner-milanovic2016'])
edge('evt.globalization', 'con.global-inequality', 'causes', 'debate', 'グローバル化が国内の格差を広げたかは、貿易・技術・政策・税制のどれを重く見るかで論争がある', ['src.wir2022-ch2', 'src.imf-ostry2016'])
edge('evt.integrated-circuit', 'evt.internet', 'enables', 'theory', '集積回路とマイクロプロセッサが、ネットワークにつながる計算機を安く大量にした', ['src.chm-silicon-engine'])
edge('con.welfare-state', 'con.great-acceleration', 'part_of', 'theory', '黄金時代の高成長は、1950年以降の大加速の社会経済の側面である', ['src.steffen2015', 'src.maddison2001-oecd'])
if 'q.ai-vs-past-revolutions' in ids:
    edge('evt.nuclear-weapons', 'q.ai-vs-past-revolutions', 'analogous', 'debate', 'AIを原爆やマンハッタン計画にたとえる類比は、統治と政策を誤らせうる（類比は部分的にしか成り立たない）', ['src.afina-lewis2023', 'src.gibbons2026-wotr'])

# ---- 理解レイヤー（提示済みにするだけ。レベルは変えない） -----------------------------
fm = open(R + 'content/cycles/0006/lesson_a.md').read().split('---')[1]
lesson_nodes = re.search(r'nodes: \[(.*?)\]', fm).group(1).split(', ')
for i in lesson_nodes:
    assert i in ids, i
    u = U['nodes'].setdefault(i, {'level': 0, 'status': 'unseen', 'history': [], 'next_review': None, 'recheck': False})
    if u['status'] == 'unseen': u['status'] = 'presented'

# ---- カリキュラム -----------------------------------------------------------------
for p in C:
    for s in p['sessions']:
        if s['id'] == 'P01-S06':
            s['status'] = 'presented'; s['nodes'] = sorted(set(lesson_nodes))
            s['lessons'] = ['output/lessons/L0006a_P01-S06.pdf', 'output/lessons/L0006b_P01-S06.pdf']

json.dump(N, open(R + 'data/graph/nodes.json', 'w'), ensure_ascii=False, indent=1)
json.dump(E, open(R + 'data/graph/edges.json', 'w'), ensure_ascii=False, indent=1)
json.dump(S, open(R + 'data/sources.json', 'w'), ensure_ascii=False, indent=1)
json.dump(U, open(R + 'data/understanding.json', 'w'), ensure_ascii=False, indent=1)
json.dump(C, open(R + 'data/curriculum.json', 'w'), ensure_ascii=False, indent=1)
print('nodes', len(N), 'edges', len(E), 'sources', len(S))
