# R2 genai-conditions：生成AIが2020年代に成立・普及した条件

- 担当：Researcher（R2）
- 調査日：2026-12-27（JST）
- 中心の問い：2020年代に、どの条件がそろって生成AIが成立・普及したのか。どれが必要条件で、どれが加速要因か。
- 方法：WebSearch で一次資料の URL を見つけ、WebFetch で本文（またはアブストラクト・公式発表）を開いて確認した。確認できなかった点は【未確認】と明記した。
- 主張の件数：38件

## 0. 全体の見取り図（Researcher としての整理。ラベル：理論／仮説）

調べた範囲からは、次の整理が最も無理が少ないと考える（これ自体は資料の要約ではなく、複数の資料を組み合わせた解釈である）。

| 区分 | 条件 | 根拠となる主張 |
|---|---|---|
| 必要条件（技術） | Transformer（2017）と「事前学習→調整」の方式 | R2-01〜03 |
| 必要条件（技術） | 規模を大きくすると性能が予測可能に伸びるという経験則（スケーリング則）と、それを実行できる計算資源 | R2-05〜07, R2-12〜14 |
| 必要条件（素材） | ウェブ規模のテキスト | R2-19〜20 |
| 普及の決め手 | 人の指示に従う調整（RLHF）と、無料の対話画面 | R2-08〜10 |
| 加速要因 | GPU・先端半導体の供給、クラウド、巨額の民間投資 | R2-14〜18 |
| 2024年以降の新しい軸 | 推論時の計算（推論モデル）、エージェント化 | R2-22〜27 |
| 制約 | データの枯渇、電力・送電網、作話、評価の難しさ | R2-20, R2-28〜34 |

注意：「必要条件」と言っても、反実仮想（Transformer がなければ別の構造で同じことが起きたか）は検証できない。地図では「この順で積み重なった」と書き、「これがなければ起きなかった」とは断定しないことを勧める。

---

## A. モデルの系譜

## 主張 R2-01
- 内容：OpenAI は2018年6月11日、Transformer を大量のラベルなしテキストで事前学習（pre-training）し、少量のラベル付きデータで個別の課題に微調整（fine-tuning）する方式を発表した（後に GPT と呼ばれる最初のモデル）。一つの汎用モデルを、最小限の変更で多様な課題に使えると述べている。
- ラベル：事実
- 確信度：high
- 出典：Improving language understanding with unsupervised learning｜OpenAI｜OpenAI｜2018｜https://openai.com/index/language-unsupervised/
- 関連ノード：con.llm、evt.transformer
- 補足：「事前学習＋微調整」という分業がここで定着した。con.llm の要約はこの二段階を区別していない（末尾の誤り指摘を参照）。

## 主張 R2-02
- 内容：Google の Devlin らは2018年10月11日に BERT を発表した。左右両方の文脈を使う双方向の事前学習を行い、出力層を一つ足すだけで11の言語処理課題で当時の最高成績を出した。
- ラベル：事実
- 確信度：high
- 出典：BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding｜Devlin, Chang, Lee, Toutanova｜arXiv:1810.04805｜2018｜https://arxiv.org/abs/1810.04805
- 関連ノード：新規候補（仮ID：evt.bert-gpt-pretraining、名称：事前学習モデルの登場（GPT・BERT、2018）、level：3、親：thm.ai-history）
- 補足：BERT は文章を「理解」する用途（検索・分類）に強く、文章を生成する GPT 系とは設計の方向が違う。2018年に「事前学習」が業界標準になった点で両者は同じ流れにある。

## 主張 R2-03
- 内容：OpenAI は2019年2月14日に GPT-2（15億パラメータ）を発表した。約800万のウェブページ（約40GB）で学習し、悪用（偽ニュース、なりすまし、スパム）への懸念から、モデルを段階的に公開する方針を取った。
- ラベル：事実
- 確信度：high
- 出典：Better language models and their implications｜OpenAI｜OpenAI｜2019｜https://openai.com/index/better-language-models/
- 関連ノード：con.llm、新規候補 evt.bert-gpt-pretraining
- 補足：学習データは Reddit で一定の評価を得たリンク先から集めた。「生成AIの悪用」が技術の公開時点から論点だったことを示す例として、教材で使える。

## 主張 R2-04
- 内容：Brown らは2020年5月に GPT-3（1750億パラメータ）を発表した。当時の密な（sparse でない）言語モデルの約10倍の規模で、追加の学習をせず、指示と数個の例を文章で与えるだけ（少数例学習、few-shot learning）で翻訳・質問応答などをこなした。一方で、少数例学習が苦手な課題があること、ウェブの大規模データで学習したことによる方法上の懸念（試験問題の混入など）も論文自身が認めている。
- ラベル：事実
- 確信度：high
- 出典：Language Models are Few-Shot Learners｜Brown ほか31名｜arXiv:2005.14165（NeurIPS 2020）｜2020｜https://arxiv.org/abs/2005.14165
- 関連ノード：con.llm、新規候補（仮ID：evt.gpt3、名称：GPT-3と少数例学習（2020）、level：3、親：thm.ai-history）
- 補足：「課題ごとにモデルを作る」から「一つのモデルに文章で頼む」への転換点。ただし GPT-3 単体は一般の人が使える製品ではなく、API 経由だった【API 公開の経緯は未確認】。

## 主張 R2-05
- 内容：Kaplan ら（2020年1月）は、言語モデルの誤差（交差エントロピー損失）が、モデルの大きさ・データ量・学習の計算量に対してべき乗則（power law）に従って下がり、傾向が7桁以上にわたって続くことを示した。幅や深さなど構造の細部の影響は小さいとした。
- ラベル：理論（経験則）
- 確信度：high
- 出典：Scaling Laws for Neural Language Models｜Kaplan, McCandlish, Henighan, Brown ほか｜arXiv:2001.08361｜2020｜https://arxiv.org/abs/2001.08361v1
- 関連ノード：新規候補（仮ID：con.scaling-laws、名称：スケーリング則（Scaling laws）、level：3、親：con.llm）
- 補足：これは観測から得た経験則で、なぜそうなるかの理論は確立していない。「大きくすれば予測どおり良くなる」という見通しが、巨額投資を正当化する根拠になった点が重要（R2-16 の投資とつながる）。

## 主張 R2-06
- 内容：Kaplan らは、限られた計算予算では「非常に大きなモデルを、比較的少ないデータで、収束前に止める」のが効率的だと結論した。これに対し Hoffmann ら（DeepMind、2022年3月）は400以上のモデルを学習して検証し、当時の大規模モデルの多くは学習不足であり、計算最適にはモデルの大きさとデータ量を同じ割合で増やすべきだとした。700億パラメータの Chinchilla は、同じ計算量で2800億パラメータの Gopher より4倍多いデータで学習し、Gopher・GPT-3・Megatron-Turing NLG（5300億）を多くの課題で上回った。
- ラベル：論争（決着の方向は Hoffmann 側が主流）
- 確信度：high（両論文の内容について）／medium（「どちらが正しいか」について）
- 出典：Training Compute-Optimal Large Language Models｜Hoffmann ほか｜arXiv:2203.15556｜2022｜https://arxiv.org/abs/2203.15556 ／ Kaplan ほか 2020（R2-05 と同じ）
- 関連ノード：新規候補 con.scaling-laws
- 補足：スケーリング則は「定数」ではなく、測り方で処方箋が変わることを示す好例。さらに後年は、推論の費用を下げるため「計算最適より小さいモデルを多いデータで学習（過学習ではなく over-training）」する実務が広がった（R2-20 で Epoch AI が Llama 3-70B を約10倍の over-training と記述）。

## 主張 R2-07
- 内容：Epoch AI の推計では、学習計算量の伸びが最も速いのは言語モデルで、2017年6月〜2024年5月の注目すべき言語モデルは年約9.5倍だった。ただし言語モデルの最前線は2020年半ば以降、年約5倍に減速した。
- ラベル：事実（推計）
- 確信度：medium
- 出典：Training Compute of Frontier AI Models Grows by 4-5x per Year｜Jaime Sevilla, Edu Roldán｜Epoch AI｜2024｜https://epoch.ai/blog/training-compute-of-frontier-ai-models-grows-by-4-5x-per-year
- 関連ノード：con.gpu-compute、新規候補 con.scaling-laws
- 補足：方法は公開資料から学習時間・機器・台数を推定する対数線形回帰。企業の非公開化で推定の誤差は増えている（R2-17）。

## 主張 R2-08
- 内容：Ouyang ら（OpenAI、2022年3月）は、GPT-3 を (1) 人が書いた模範回答による教師あり微調整、(2) 人がモデルの回答を順位付けしたデータを使う人間のフィードバックによる強化学習（RLHF：Reinforcement Learning from Human Feedback）で調整し、InstructGPT とした。人による評価では、13億パラメータの InstructGPT の回答が、約100倍大きい1750億パラメータの GPT-3 の回答より好まれた。真実性が上がり有害な出力が減った一方、単純な誤りは残ると著者自身が述べている。
- ラベル：事実
- 確信度：high
- 出典：Training language models to follow instructions with human feedback｜Ouyang ほか｜arXiv:2203.02155（NeurIPS 2022）｜2022｜https://arxiv.org/abs/2203.02155v1
- 関連ノード：新規候補（仮ID：con.post-training-rlhf、名称：事後学習と人間のフィードバックによる強化学習（RLHF）、level：3、親：con.llm）
- 補足：「規模だけでは使いやすくならない」ことを示した結果。評価は OpenAI の利用者の質問分布での人の好みであり、あらゆる能力で小さいモデルが勝ったという意味ではない。教材では「好まれた」を「賢い」と言い換えないこと。

## 主張 R2-09
- 内容：「規模を大きくするだけでは、利用者の意図に沿うようにはならない」（大意）という問題意識が InstructGPT の出発点であり、事前学習で得た能力と、使える製品にするための事後学習（post-training）は別の工程である。
- ラベル：理論
- 確信度：high
- 出典：Ouyang ほか 2022（R2-08 と同じ）｜https://arxiv.org/abs/2203.02155v1
- 関連ノード：con.llm、新規候補 con.post-training-rlhf
- 補足：IT営業向けのたとえ：事前学習は「大量の文書を読み込んだ新人」、事後学習は「顧客対応の研修」。研修だけでは知識は増えない。

---

## B. ChatGPT と普及

## 主張 R2-10
- 内容：OpenAI は2022年11月30日に ChatGPT を公開した。GPT-3.5 系のモデルを、InstructGPT と同じ基本方式（RLHF）で対話向けに調整したもので、Azure のスーパーコンピューターで学習した。公式発表自身が、もっともらしいが誤った答えを出す、言い回しの小さな違いに敏感、冗長、あいまいな質問を聞き返さずに推測する、といった限界を挙げていた。
- ラベル：事実
- 確信度：high
- 出典：Introducing ChatGPT｜OpenAI｜OpenAI｜2022｜https://openai.com/index/chatgpt/
- 関連ノード：evt.chatgpt
- 補足：新しい基盤技術の発明ではなく、既存技術（GPT-3.5＋RLHF）を無料の対話画面で提供したことが普及の決め手だった、という整理が資料と整合する。クラウド（Azure）が学習基盤だった点は con.gpu-compute とつながる。

## 主張 R2-11
- 内容：OpenAI の公式発表（2026年2月27日）によると、ChatGPT の週間利用者は9億人超、個人の有料会員は5000万人超、業務で使う有料ビジネス利用者は900万人超だった。2025年10月時点の公表値は週8億人だった（報道による）。
- ラベル：事実（企業の自己申告）
- 確信度：medium
- 出典：Scaling AI for everyone｜OpenAI｜OpenAI｜2026｜https://openai.com/blog/scaling-ai-for-everyone ／ ChatGPT reaches 900M weekly active users｜Aisha Malik｜TechCrunch｜2026｜https://techcrunch.com/2026/02/27/chatgpt-reaches-900m-weekly-active-users
- 関連ノード：evt.chatgpt
- 補足：「週間利用者」の定義（重複の除き方など）は公表されておらず、第三者の監査もない。さらに2026年7月31日、OpenAI は「当社のモデルは10億超の利用者と200万超の企業に届いている」と発表したと AFP が報じた（https://www.freemalaysiatoday.com/category/business/2026/08/01/openai-says-has-more-than-1-billion-active-users）。ただしこれは ChatGPT 以外（Codex など）を含み、週間か月間かが明記されていないため、「ChatGPT の週間利用者10億人」と書いてはならない。OpenAI 原文は今回未確認。

---

## C. 計算資源・半導体・クラウド

## 主張 R2-12
- 内容：Epoch AI（2024年5月）によると、注目すべきAIモデルの学習計算量は2010〜2024年5月に年約4.1倍（90%信頼区間3.7〜4.6倍）、最前線（その時点の計算量上位10）のモデルは年約5.3倍で伸びた。推奨する要約は「年4〜5倍」。年4倍は約6か月で倍増に相当する（Epoch 自身はこの換算を書いていない）。
- ラベル：事実（推計）
- 確信度：medium
- 出典：Training Compute of Frontier AI Models Grows by 4-5x per Year｜Sevilla, Roldán｜Epoch AI｜2024｜https://epoch.ai/blog/training-compute-of-frontier-ai-models-grows-by-4-5x-per-year
- 関連ノード：con.gpu-compute、evt.deep-learning
- 補足：333件の計算量推計に基づく。ムーアの法則（約2年で倍）よりはるかに速く、差は「チップ1枚の性能向上」だけでなく「台数と支出の増加」で埋められていることを意味する（R2-14 のチップ性能の伸びと比較）。

## 主張 R2-13
- 内容：Epoch AI の傾向一覧（2026年11月5日更新）では、最前線の言語モデルの学習計算量は2020年以降年5倍（約5.2か月で倍増）、学習費用は年3.5倍（約7か月で倍増）。計算量上位5モデルの学習計算量は2020年以降約1万倍になった。
- ラベル：事実（推計）
- 確信度：medium
- 出典：Trends in AI（Data on AI）｜Epoch AI｜Epoch AI｜2026（11月5日更新）｜https://epoch.ai/trends%23data
- 関連ノード：con.gpu-compute
- 補足：AI Index 2025 も Epoch の推計を引用し、注目モデルの学習計算量は約5か月、データセットの大きさは約8か月で倍増とする（https://hai.stanford.edu/assets/files/hai_ai-index-report-2025_chapter1_final.pdf）。

## 主張 R2-14
- 内容：同じ Epoch AI の一覧では、AIチップの1ドルあたり性能は2023年以降年49%（約1.7年で倍増）、GPU の1ワットあたり演算性能は2008年以降年34%（約2.4年で倍増）で伸びている。一方、四半期ごとに販売されるAIチップの合計計算能力は年2.5倍（約9か月で倍増）。
- ラベル：事実（推計）
- 確信度：medium
- 出典：Trends in AI｜Epoch AI｜2026｜https://epoch.ai/trends%23data
- 関連ノード：con.gpu-compute、con.semiconductor
- 補足：チップの効率は年数十%しか伸びないのに、学習計算量は年5倍。差は「買う台数とお金」で埋めている、という構図が数字で読める。だから投資（R2-16）と電力（R2-28〜30）が制約になる。

## 主張 R2-15
- 内容：NVIDIA の2027会計年度第3四半期（2026年10月25日終了、11月17日発表）の売上高は1158億ドル（前年同期比103%増）、うちデータセンター部門が1076億ドル（同110%増）だった。第4四半期の見通しは1300億ドル±3%で、中国向けのデータセンター用演算製品の売上はゼロと仮定している。
- ラベル：事実
- 確信度：high
- 出典：NVIDIA Announces Financial Results for Third Quarter Fiscal 2027｜NVIDIA｜NVIDIA（投資家向け発表）｜2026｜https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/
- 関連ノード：con.gpu-compute、con.semiconductor
- 補足：売上の9割以上がデータセンター向けで、ゲーム用GPUの会社から「AI計算の会社」に変わったことを示す。中国売上ゼロの仮定は米国の輸出規制（R3 の担当）と直結する。時事候補 T2 を参照。

## 主張 R2-16
- 内容：TSMC の2026年第3四半期（9月30日終了、10月15日発表）の売上高は1兆4942億台湾ドル（467.2億米ドル）。ウェハー売上のうち 2nm が8%、3nm が33%、5nm が28%、7nm が10%で、7nm 以下の先端技術が79%を占めた。第4四半期の見通しは523〜543億米ドル。
- ラベル：事実
- 確信度：high
- 出典：TSMC 3Q26 決算発表（Form 6-K）｜TSMC｜米国証券取引委員会（SEC EDGAR）｜2026｜https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm
- 関連ノード：con.semiconductor、con.gpu-compute
- 補足：先端品の売上が8割近いことは確認できたが、「世界の先端ロジック製造のうち TSMC が何割か」という集中度の数値は今回、一次資料で確認できなかった【未確認】。地政学的リスク（台湾への集中）を教材で論じる場合は、別途業界統計の確認が必要。

## 主張 R2-17
- 内容：Epoch AI の一覧（2026年11月）によると、世界のAI計算能力の71%を5つの大手クラウド事業者（ハイパースケーラー）が所有している。最大の既知のAIデータセンターは H100 換算で約150万個分（米メンフィスの Colossus 2）。1ギガワット級のAIデータセンターは建設に約2年、初期投資に約380億ドルかかると推計している。
- ラベル：事実（推計）
- 確信度：medium
- 出典：Trends in AI｜Epoch AI｜2026｜https://epoch.ai/trends%23data
- 関連ノード：con.gpu-compute、新規候補（仮ID：con.cloud-hyperscalers、名称：クラウドと大手計算基盤事業者、level：3、親：con.gpu-compute）
- 補足：AI Index 2026 は、世界のAI計算能力が2022年以降年約3.3倍で伸び、H100換算約1710万個に達したとする（https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_1_research_development.pdf）。生成AIは「クラウドで借りる計算」がなければ大学や中小企業から使えず、普及の基盤でもあり集中の原因でもある。

---

## D. 投資と産業

## 主張 R2-18
- 内容：AI Index 2026 によると、2025年の世界の企業によるAI投資は過去最高の5816.9億ドル（民間投資3446.6億ドル、M&A 2144.4億ドル）。国・地域別では米国2858.8億ドル、欧州209.2億ドル、中国124.1億ドル。
- ラベル：事実（推計）
- 確信度：medium
- 出典：Economy｜The 2026 AI Index Report｜Stanford HAI｜2026｜https://hai.stanford.edu/ai-index/2026-ai-index-report/economy
- 関連ノード：q.why-genai-2020s、新規候補（仮ID：con.ai-investment、名称：AIへの民間投資の集中、level：3、親：q.why-genai-2020s）
- 補足：中国の数値は民間ベンチャー投資の統計に基づくため、国家・国有企業による資金は十分に反映されないと考えられる【未確認：AI Index の方法注記は今回未読】。米中比較で「中国は投資が少ないのに追いついている」と単純化しないこと（R2-19 も参照）。生成AIに限った投資額は2026年版のページでは確認できなかった。

## 主張 R2-19
- 内容：AI Index 2026 によると、2025年に発表された注目すべきAIモデル102件のうち、産業界が93件、学術界が2件（産業界の比率91.2%）。国別では米国59件、中国35件、韓国8件。
- ラベル：事実
- 確信度：high
- 出典：AI Index Report 2026, Chapter 1: Research and Development｜Stanford HAI｜2026｜https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_1_research_development.pdf
- 関連ノード：q.why-genai-2020s、新規候補 con.ai-investment
- 補足：最先端の研究が大学から企業に移ったことの指標。理由は計算費用（R2-13）。同章によれば、102件中81件は学習コードを公開せず、最前線企業はパラメータ数の公表をやめている。性能では、対戦式評価で米国の最上位モデル（1503点）が中国の最上位（1464点）を2.7%上回る（https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf）。

## 主張 R2-20
- 内容：AI Index 2025 が引用する Epoch AI の推計では、学習費用（クラウドのレンタル価格換算・インフレ調整）は GPT-4（2023）が約7900万ドル、Llama 3.1-405B（2024）が約1億7000万ドル。企業の開示が減り、推計は難しくなっている。
- ラベル：事実（推計）
- 確信度：medium
- 出典：Artificial Intelligence Index Report 2025, Chapter 1｜Stanford HAI｜2025｜https://hai.stanford.edu/assets/files/hai_ai-index-report-2025_chapter1_final.pdf
- 関連ノード：con.gpu-compute、新規候補 con.ai-investment
- 補足：この数字は最終の学習1回分の機器費用の推計で、研究開発全体・人件費・失敗した試行は含まない。DeepSeek-V3 の「約600万ドル」も同じ種類の限定的な数字で、比較の際に注意が要る（R2-25）。

## 主張 R2-21
- 内容：IEA によれば、大手テック企業の設備投資は2025年に4000億ドルを超え、2026年はさらに約75%増える見込み。データセンター投資は2025年に5500億ドルを超えた（前年比17%増）。
- ラベル：事実（推計）
- 確信度：medium
- 出典：Key Questions on Energy and AI, Executive summary｜IEA｜IEA｜2026｜https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary ／ Powering Artificial Intelligence｜IEA｜IEA｜2026｜https://www.iea.org/files/cd360a30-aaef-43cd-84e6-a125c3a0bc67/PoweringArtificialIntelligence.pdf
- 関連ノード：con.ai-energy-demand、新規候補 con.ai-investment
- 補足：投資の回収（収益化）が見通しどおり進むかは論争点で、IEA 自身も「すべての計画が実現するわけではない」と書く。「バブルか否か」は予測であり、教材では前提と観測指標（設備投資、クラウド売上、利用者数、AI企業の収益）を示す形にする。

---

## E. データ

## 主張 R2-22
- 内容：Common Crawl はウェブを2008年から定期的に収集し、ペタバイト単位の公開データとして配布している。GPT-2 のデータは Reddit のリンク先約800万ページ（R2-03）だった。
- ラベル：事実
- 確信度：medium
- 出典：Overview｜Common Crawl Foundation｜Common Crawl｜2026（閲覧）｜https://commoncrawl.org/overview
- 関連ノード：con.big-data
- 補足：Common Crawl の公式概要ページ自体には、LLM の学習に使われているという記述はなかった。GPT-3 の学習データの大部分が Common Crawl 由来であることは GPT-3 論文本文に書かれているはずだが、今回はアブストラクトしか確認していない【未確認】。著作権・同意の問題（オプトアウト登録の存在）は R3 側の論点。

## 主張 R2-23
- 内容：Villalobos ら（Epoch AI、2024年6月）は、品質と重複を調整した人間が書いた公開テキストの総量を約300兆トークン（90%信頼区間100兆〜1000兆）と推計し、これを使い切る時期を2026〜2032年（80%信頼区間）とした。計算最適な学習なら約2028年、5倍の over-training なら約2027年に使い切るとした。
- ラベル：仮説（予測）
- 確信度：medium
- 出典：Will We Run Out of Data? Limits of LLM Scaling Based on Human-Generated Data｜Villalobos, Ho, Sevilla, Besiroglu, Heim, Hobbhahn｜Epoch AI｜2024｜https://epoch.ai/blog/will-we-run-out-of-data
- 関連ノード：con.big-data、新規候補（仮ID：con.data-wall、名称：学習データの枯渇（データの壁）、level：3、親：con.big-data）
- 補足：対象は公開テキストのみで、画像・動画・非公開データは含まない。合成データ（AIが作ったデータ）の効果は「まだよく分かっていない」とし、数学やプログラミングなど狭い分野でのみ確かに効いたとする。同じページ内で図の注記が2025〜2030年と書いており、範囲の記述に揺れがある。2026年現在、この予測期間に入っており、実際に枯渇が進歩を止めているかは観測指標として追う価値がある。

---

## F. 推論モデルと推論時の計算

## 主張 R2-24
- 内容：OpenAI は2024年9月12日、強化学習で訓練し、答える前に長い思考の連鎖（chain of thought）を内部で生成する o1 を発表した。学習時の計算と、推論時（考える時間）の計算の両方を増やすと性能が上がり続けるとした。数学競技 AIME 2024 では GPT-4o の平均約12%に対し、o1 は1回の解答で平均74%だった。
- ラベル：事実（企業の自己申告を含む）
- 確信度：high（発表内容）／medium（性能値）
- 出典：Learning to reason with LLMs｜OpenAI｜OpenAI｜2024｜https://openai.com/index/learning-to-reason-with-llms/
- 関連ノード：evt.agents-multimodal、新規候補（仮ID：con.test-time-compute、名称：推論モデルと推論時の計算（Test-time compute）、level：3、親：con.llm）
- 補足：スケーリングの軸が「学習を大きくする」から「使うときに多く考えさせる」へ広がった。これは利用時の計算・電力需要を増やす方向に働く（IEA も推論・エージェントを電力需要の上振れ要因に挙げる、R2-29）。OpenAI は生の思考過程を利用者に見せない方針を取った。

## 主張 R2-25
- 内容：DeepSeek-AI は2025年1月22日に DeepSeek-R1 を arXiv で公開し、2025年9月17日に査読を経て Nature（645巻633–638頁）に掲載された。人間が書いた推論の手本を使わず、正解に報酬を与える強化学習だけで、自己点検や検証といった推論の振る舞いが現れたと報告した。数学ベンチマークで R1-Zero が77.9%、R1 が79.8%。言語の混在、プロンプトへの敏感さ、ソフトウェア工学での改善の小ささを限界として挙げる。
- ラベル：事実
- 確信度：high
- 出典：DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning｜DeepSeek-AI（Guo ほか）｜Nature 645, 633–638｜2025｜https://arxiv.org/abs/2501.12948 ／ 人工知能：DeepSeek-R1 AIモデルの背後にある科学｜Nature ダイジェスト（Nature Asia）｜2025｜https://www.natureasia.com/ja-jp/research/highlight/15345
- 関連ノード：evt.agents-multimodal、新規候補 con.test-time-compute
- 補足：主要な LLM として初めて査読を受けた例とされる（Scientific American の報道）。重みが公開され、推論モデルの方法が誰でも検証・再現できるようになった点が o1 との大きな違い。

## 主張 R2-26
- 内容：Nature 論文の補足資料によれば、R1 自体の学習費用は約29.4万ドル相当で、土台の基盤モデルに約600万ドルかかった。主に NVIDIA H800（2023年に米国の輸出規制で中国への販売が禁じられたチップ）で学習した。2025年1月には OpenAI の出力を使って学習したとの疑い（蒸留）が報じられたが、DeepSeek は査読者に対し OpenAI の推論例を写して学んだのではないと回答した。ただし基盤モデルのウェブデータにAI生成文が含まれた可能性は認めている。
- ラベル：論争
- 確信度：medium
- 出典：Secrets of Chinese AI Model DeepSeek Revealed in Landmark Paper｜著者名未確認｜Scientific American｜2025｜https://scientificamerican.com/article/secrets-of-chinese-ai-model-deepseek-revealed-in-landmark-paper
- 関連ノード：新規候補 con.test-time-compute、con.gpu-compute
- 補足：「600万ドルで最先端」という当時の報道は、研究開発全体・試行錯誤・機器の購入費を含まない数字。安く作れたこと自体より、「計算資源の制約下でも効率化で追いつける」ことが論点。米国の輸出規制の効果をめぐる論争（R3）とつながる。PMC 版の論文本文（https://pmc.ncbi.nlm.nih.gov/articles/PMC12443585/）は取得できず未読。著者名は記事ページで確認していない。

---

## G. エージェント・マルチモーダル・2025〜2026年の展開

## 主張 R2-27
- 内容：2026年12月時点の主要各社の最新の公式発表は次のとおり。OpenAI：GPT-6 Astra（2026年9月に限定公開開始、12月11日まで更新。コンピューター操作の評価 OSWorld 2.0 で72.6%と自己申告）。Google：Gemini 4 Neon・Carbon・Hydrogen（2026年11月の発表まとめ、12月3日公開）。Anthropic：Claude Opus 5.6・Sonnet 5.6（2026年12月21日）。いずれも、コーディング、コンピューター操作、長時間の自律作業（エージェント）を主な売りにしている。
- ラベル：事実（性能は企業の自己申告）
- 確信度：medium
- 出典：GPT-6 Astra: A new generation of intelligence｜OpenAI｜2026｜https://openai.com/index/gpt-6-astra/ ／ The latest AI news we announced in November 2026｜Google｜2026｜https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-november-2026/ ／ Introducing Claude Opus 5.6 and Claude Sonnet 5.6｜Anthropic｜2026｜https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
- 関連ノード：evt.agents-multimodal
- 補足：モデルの名前と順位は数か月で入れ替わるため、教材には「2026年12月時点」と明記し、固有名より傾向（エージェント化、マルチモーダル化、推論）を中心に書くべき。各社の性能値は第三者評価ではない。GPT-5 は2025年8月7日発表（TechCrunch 報道：https://techcrunch.com/2025/08/07/openais-gpt-5-is-here/、OpenAI 原文は未確認）。

## 主張 R2-28
- 内容：AI Index 2026 によると、コンピューター操作の評価 OSWorld の正答率は2024年の約5%から2025年に66.3%へ上がったが、人の基準（72.35%）にはまだ届かない。最も難しい問題集の一つ Humanity's Last Exam の正答率は1年で10%未満から38.3%に上がった。
- ラベル：事実
- 確信度：high
- 出典：The 2026 AI Index Report｜Stanford HAI｜2026｜https://hai.stanford.edu/ai-index/2026-ai-index-report ／ Chapter 2: Technical Performance｜https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf
- 関連ノード：evt.agents-multimodal
- 補足：エージェントの能力は急伸しているが、「人並み」に届いていない分野も残る。evt.agents-multimodal の「分野差が大きい」という記述と整合する。

## 主張 R2-29
- 内容：AI Index 2026 によると、AIを使う組織の割合は世界で2023年の55%から2025年の88%に上がった。生成AIは3年で普及率53%に達し、同じ段階のインターネットやパソコンより速い。
- ラベル：事実（調査に基づく推計）
- 確信度：medium
- 出典：Economy｜The 2026 AI Index Report｜Stanford HAI｜2026｜https://hai.stanford.edu/ai-index/2026-ai-index-report/economy
- 関連ノード：evt.chatgpt、q.why-genai-2020s
- 補足：「使っている」の定義は調査に依存し、業務の中核に組み込まれているかとは別。普及の速さはスマートフォン・インターネットという既存の配布網（evt.digital-revolution）の上に乗ったためと考えられる（解釈）。

---

## H. 電力

## 主張 R2-30
- 内容：IEA "Energy and AI"（2025年）の推計では、世界のデータセンターの電力消費は2024年に約415TWh（世界の電力消費の約1.5%）で、基本ケースでは2030年に約945TWh（3%弱）へ倍増する。2030年までの増加の約8割は米国と中国による。AI向けの高速サーバーの電力は年約30%伸びる。
- ラベル：事実（2024年値は推計）／仮説（2030年は予測）
- 確信度：medium
- 出典：Energy demand from AI｜IEA｜IEA｜2025｜https://iea.org/reports/energy-and-ai/energy-demand-from-ai
- 関連ノード：con.ai-energy-demand
- 補足：2035年の感度分析では、約700TWh（逆風）〜1700TWh超（急拡大）と幅が大きい。

## 主張 R2-31
- 内容：IEA の2026年の更新（Key Questions on Energy and AI）では、データセンターの電力消費は2025年に485TWh（前年比17%増、うちAI向けは50%増）で、2030年に約950TWh（世界の電力需要の約3%）へ倍増する見通し。AI向けデータセンターの消費は2025〜2030年に3倍になる。送電網への接続、機器、チップ供給のボトルネックが、より急激なシナリオの可能性を下げているとする。
- ラベル：事実（2025年値は推計）／仮説（予測）
- 確信度：medium
- 出典：Key Questions on Energy and AI, Executive summary｜IEA｜IEA｜2026｜https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary
- 関連ノード：con.ai-energy-demand
- 補足：ページに正確な公開日がない（IEA 2026 と引用指定）。IEA は2026年12月10日、データセンター電力需要の見通しを近く更新すると述べている（T1）。

## 主張 R2-32
- 内容：IEA "Powering Artificial Intelligence"（2026年、フランス G7 議長国向け）によると、データセンターは2025年の先進国の電力需要増加の20%超を占めた。北バージニア、テキサス（ERCOT）、フィンランドなどでは送電網への接続待ちが現在の最大負荷を上回り、データセンターは2〜3年で建つが送電網の増強はそれよりずっと長くかかる。米国の州・地方政府が2026年前半に導入したデータセンターの一時停止措置は、2025年通年の約5倍に上った。
- ラベル：事実
- 確信度：medium
- 出典：Powering Artificial Intelligence｜IEA｜IEA｜2026｜https://www.iea.org/files/cd360a30-aaef-43cd-84e6-a125c3a0bc67/PoweringArtificialIntelligence.pdf
- 関連ノード：con.ai-energy-demand
- 補足：AIの制約が「チップ」から「電力・送電網・地域の合意」に移りつつあることを示す。世界全体では電力の数%でも、特定の地域に集中する（2025年に容量の約60%がクラスターに集中）ため、局所的には深刻になる。

---

## I. 限界：作話と評価の難しさ

## 主張 R2-33
- 内容：OpenAI の Kalai ら（2025年9月5日）は、言語モデルが作話（hallucination：もっともらしい誤りを自信をもって述べること）をする理由として、(1) 事前学習は正しい例から次の語を予測するだけなので、誕生日のような規則性のない低頻度の事実は原理的に予測しにくい、(2) 正答率だけで採点する評価が「分からない」と答えるより当てずっぽうを有利にする、を挙げた。対策として、自信のある誤りを重く減点し、適切な「分からない」に部分点を与えるよう主要な評価を改めるべきだとした。
- ラベル：理論
- 確信度：medium
- 出典：Why language models hallucinate｜Kalai, Vempala, Nachum ほか｜OpenAI｜2025｜https://openai.com/index/why-language-models-hallucinate/
- 関連ノード：新規候補（仮ID：con.hallucination、名称：作話（Hallucination）、level：3、親：con.llm）
- 補足：同ページの例では、SimpleQA で o4-mini は正答24%・誤答75%・棄権1%、gpt-5-thinking-mini は正答22%・誤答26%・棄権52%。正答率がほぼ同じでも誤答率は大きく違う。作話を企業自身が分析した文書であり、独立の研究による検証は今回確認していない。ChatGPT の公式発表（2022）も同じ限界を最初から認めていた（R2-10）。

## 主張 R2-34
- 内容：AI Index 2026 は、何年も難しいはずの評価が数か月で飽和すること、試験問題が学習データに混入すること（汚染、contamination）で得点が水増しされうること、第三者の評価で開発元の公表値より低い結果が出た例があることを指摘している。代表的なベンチマークでも無効な問題の割合が MMLU 数学の2%から GSM8K の42%まであるとする。
- ラベル：事実
- 確信度：high
- 出典：AI Index Report 2026, Chapter 2: Technical Performance｜Stanford HAI｜2026｜https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf
- 関連ノード：新規候補（仮ID：con.ai-evaluation、名称：AIの評価とベンチマークの限界、level：3、親：con.llm）
- 補足：GPT-3 論文（2020）もウェブデータによる汚染の懸念を認めていた（R2-04）。企業発表の性能値（R2-27）を教材で使う際の注意書きの根拠になる。AI Index 2026 は2025年に報告されたAI事故が過去最多の362件とも記す（https://hai.stanford.edu/ai-index/2026-ai-index-report）。

## 主張 R2-35
- 内容：最前線の閉じたモデルと、重み公開（open-weight）の最上位モデルの性能差は、AI Index 2026 によると3.3%（2024年8月の0.5%から拡大）。
- ラベル：事実
- 確信度：medium
- 出典：AI Index Report 2026, Chapter 2｜Stanford HAI｜2026｜https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf
- 関連ノード：新規候補 con.ai-investment
- 補足：同じ章の本文では3.4%と書かれ、数字に小さな揺れがある。DeepSeek-R1 で一時「追いついた」と見えた差が、その後また開いた可能性を示すが、単一の対戦式評価に基づく。

---

## J. 必要条件と加速要因についての主張

## 主張 R2-36
- 内容：学習計算量の伸び（年4〜5倍）は、チップ効率の伸び（年数十%）を大きく上回っており、その差は支出と台数の増加で埋められている。したがって2020年代の生成AIの発展は、技術的発見だけでなく、スケーリング則を根拠にした資本の大量投入（産業界への集中）によって加速された。
- ラベル：理論（複数資料からの推論）
- 確信度：medium
- 出典：Epoch AI Trends（https://epoch.ai/trends%23data）、Kaplan ほか 2020（https://arxiv.org/abs/2001.08361v1）、AI Index 2026 Chapter 1（https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_1_research_development.pdf）
- 関連ノード：q.why-genai-2020s
- 補足：最も強い反論：InstructGPT（R2-08）や DeepSeek-R1（R2-26）は、規模より方法の工夫（事後学習、強化学習、効率化）が決定的だったことを示す。両者は排他的ではなく、「規模が能力の土台を作り、方法の工夫が使える形にした」と書くのが妥当。

## 主張 R2-37
- 内容：ChatGPT の普及は、新しい基盤モデルの発明ではなく、既存の GPT-3.5 系モデルに RLHF で対話調整を施し、無料の対話画面で公開したことによる。2020年の GPT-3 の能力と2022年の爆発的普及の間の差は、主に「使い方（インターフェース）と調整」にあった。
- ラベル：理論（解釈）
- 確信度：medium
- 出典：Introducing ChatGPT｜OpenAI｜2022｜https://openai.com/index/chatgpt/ ／ Ouyang ほか 2022｜https://arxiv.org/abs/2203.02155v1
- 関連ノード：evt.chatgpt、q.why-genai-2020s
- 補足：別の見方：スマートフォンとインターネットの普及（evt.digital-revolution）、クラウドでの大規模提供能力、報道による注目の連鎖も普及の速さに寄与した。どれが決定的かは検証しにくい。

## 主張 R2-38
- 内容：2024年以降、制約の重心は「アルゴリズムとチップ」から「電力・送電網・データ・資本の回収」に移りつつある。IEA は送電網・機器・チップのボトルネックを挙げ、Epoch AI は公開テキストの枯渇を2026〜2032年と予測し、IEA は投資計画のすべては実現しないと述べている。
- ラベル：仮説
- 確信度：medium
- 出典：IEA Key Questions on Energy and AI（https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary）、IEA Powering Artificial Intelligence（https://www.iea.org/files/cd360a30-aaef-43cd-84e6-a125c3a0bc67/PoweringArtificialIntelligence.pdf）、Villalobos ほか 2024（https://epoch.ai/blog/will-we-run-out-of-data）
- 関連ノード：q.why-genai-2020s、con.ai-energy-demand
- 補足：反証条件：送電網の接続待ちが解消されるのに計算量の伸びが鈍る、あるいは合成データで公開テキストの枯渇後も性能が伸び続ける、といった観測があれば、この見方は修正が必要。観測指標：データセンターの電力消費（IEA）、大手の設備投資、学習計算量の伸び（Epoch）、AI企業の収益。

---

## 時事候補（教材第10節用。技術・産業・電力・半導体側）

### T1（第一推薦）IEA「エネルギーとAIに関する政府・産業プラットフォーム」初会合（2026年12月10日）
- 一次資料：IEA convenes government and industry leaders to address key issues in fast-moving field of energy and AI｜IEA｜2026-12-10｜https://www.iea.org/news/iea-convenes-government-and-industry-leaders-to-address-key-issues-in-fast-moving-field-of-energy-and-ai
- 内容：パリの IEA 本部で初会合。政府・テック企業・機器メーカー・電力会社から80人超が参加。2026年の IEA 閣僚会合で各国エネルギー相が設置を求めた。IEA は「Energy and AI Observatory」に国別のAI電力需要・データセンター容量、衛星によるデータセンター建設の追跡、政策トラッカーを追加し、データセンター電力需要の見通しを近く更新すると表明。フランスの G7 議長国向け報告書 "Powering Artificial Intelligence" を提示。
- 既存ノードとの因果：con.ai-energy-demand（AIの電力需要が国際機関の議題になった）→ 国際制度（G7・IEA という政府間の枠組み）→ 送電網・地域の合意という制約（R2-32）。生成AIの成立条件の「次の制約」を示す出来事として、本教材の問いに最も直結する。

### T2 NVIDIA 2027会計年度第3四半期決算（2026年11月17日）
- 一次資料：NVIDIA Announces Financial Results for Third Quarter Fiscal 2027｜NVIDIA｜2026-11-17｜https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/
- 内容：売上1158億ドル（前年比103%増）、データセンター1076億ドル（同110%増）。第4四半期見通し1300億ドルで、中国向けデータセンター演算製品の売上をゼロと仮定。
- 既存ノードとの因果：con.gpu-compute・con.semiconductor（計算資源への需要が単一企業の売上に集中）→ 米中の輸出規制（R3 側、規制ノード）→ 中国の効率化路線（DeepSeek、R2-26）。12月には米国での輸出規制強化の動き（上院銀行委員会の書簡 2026-12-14：https://www.banking.senate.gov/wp-content/uploads/2026/12/2026.12.14-Letter-to-Commerce-re-Export-Control-Actions.pdf ※未読、URLの存在のみ検索で確認）もあり、R3 と調整が必要。

### T3 TSMC 2026年第3四半期決算（2026年10月15日）
- 一次資料：TSMC 3Q26 決算（Form 6-K）｜TSMC／SEC EDGAR｜2026-10-15｜https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm
- 内容：売上467.2億ドル、7nm 以下の先端品がウェハー売上の79%、2nm が8%に。
- 既存ノードとの因果：evt.digital-revolution・con.semiconductor（トランジスタ微細化の延長線）→ con.gpu-compute → 地理的集中のリスク（台湾）。ただし集中度の数値は未確認のため、使う場合は追加確認が必要。

---

## 担当範囲で見つけた、地図にない重要な概念

1. **事前学習モデルの登場（GPT・BERT、2018）**：仮ID evt.bert-gpt-pretraining（level 3、親 thm.ai-history）。Transformer（2017）と ChatGPT（2022）の間をつなぐ段階が地図にない。
2. **GPT-3と少数例学習（2020）**：仮ID evt.gpt3。
3. **スケーリング則**：仮ID con.scaling-laws（親 con.llm）。投資と計算資源を因果でつなぐ鍵。Kaplan と Chinchilla の論争を含める。
4. **事後学習・RLHF**：仮ID con.post-training-rlhf（親 con.llm）。ChatGPT 普及の直接の技術的要因。
5. **推論モデルと推論時の計算**：仮ID con.test-time-compute（親 con.llm）。2024年以降のスケーリングの新しい軸で、電力需要ともつながる。
6. **作話（Hallucination）**：仮ID con.hallucination（親 con.llm）。
7. **AIの評価とベンチマークの限界**：仮ID con.ai-evaluation（親 con.llm）。
8. **学習データの枯渇（データの壁）**：仮ID con.data-wall（親 con.big-data）。
9. **AIへの民間投資と産業界への集中**：仮ID con.ai-investment（親 q.why-genai-2020s）。
10. **クラウドと大手計算基盤事業者**：仮ID con.cloud-hyperscalers（親 con.gpu-compute）。
11. 補足候補（今回は主張を立てず）：オープンウェイト（重み公開）と閉じたモデルの対立、輸出規制と計算資源の地政学（R3 と調整）。

## 既存ノードの誤り・古さの疑い

1. **evt.chatgpt**：要約「2022年11月、…急速に普及した」に日付（11月30日）と数値・出典がない。出典 src.openai-chatgpt を付け、普及の数値は「2026年2月27日時点で週9億人超（OpenAI 公表、定義非公開）」のように時点と限界つきで書くべき。「2か月で1億人」のような広く流布した数字は今回一次資料で確認できなかったので、使わないこと【未確認】。また、「ChatGPT は新技術ではなく既存モデル＋RLHF＋対話画面」という点が抜けている。
2. **con.llm**：「大量のテキストで学習し、文章の続きを予測することを基本にして」は事前学習だけの説明で、事後学習（指示への追従の調整、RLHF、推論のための強化学習）が抜けている。今のチャットAIの振る舞いの多くは事後学習で決まる（R2-08、R2-24、R2-25）。また、現在のモデルはテキストだけでなく画像・音声も扱う（マルチモーダル）ため、「言語モデル」の定義の範囲を補足すべき。
3. **con.gpu-compute**：「GPUと大規模な計算資源」だけで、成長の速さ（年4〜5倍、Epoch AI）、クラウドへの集中（5社で71%）、先端製造の集中（TSMC）、Google の TPU など GPU 以外の専用チップが書かれていない。
4. **con.big-data**：ウェブデータの具体（Common Crawl）と、枯渇の予測（2026〜2032年）という「制約」の面が抜けている。
5. **con.ai-energy-demand**：数値がない。IEA の2024年415TWh（2025年報告）と、2026年更新の2025年485TWh・2030年約950TWhを、推計であることを明記して追加すべき。「電力供給やコストが制約になり得る」は、2026年には送電網の接続待ちや地方の一時停止措置として現実化しつつある（R2-32）。
6. **evt.agents-multimodal**：「2024〜2026年」の範囲は妥当。推論モデルの起点として o1（2024年9月12日）と DeepSeek-R1（2025年1月、Nature 2025年9月）を明記し、2026年12月時点の最新例（GPT-6 Astra、Gemini 4、Claude Opus 5.6）は「時点つき」で書くこと。
7. **evt.deep-learning**：問題なし。ただし2010年以降の学習計算量の伸びの数値（Epoch AI）を補足すると、以後のノードとつながりが明確になる。

## 確認できなかったURL・資料（Verifier への申し送り）
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12443585/ （DeepSeek-R1 Nature 論文の PMC 版）：取得許可が得られず未読。論文の内容は arXiv の抄録と Nature Asia の解説で確認した。
- https://www.npr.org/2026/12/21/nx-s1-6087207/congress-nvidia-china-export-control-bill ：サイト側の制限で取得不可。
- 上院銀行委員会の書簡（2026-12-14）：検索結果で存在のみ確認、本文未読。
- OpenAI の2026年7月31日「10億超の利用者」の原文：未確認（AFP 経由の報道のみ）。
- GPT-3 論文本文の学習データ構成（Common Crawl の比率）：未確認。
- TSMC の世界先端ロジック製造シェア：未確認。
- 一部のページは WebFetch の保存版（stored copy、取得日2026年10〜12月）から読んだ。
