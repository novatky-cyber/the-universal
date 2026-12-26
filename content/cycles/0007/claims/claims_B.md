# 主張リスト（サイクル0007、B）

各主張を出典と突き合わせて判定してください。ラベル：事実／理論／論争／規範／仮説／未知。

## R2-01
- 内容：OpenAI は2018年6月11日、Transformer を大量のラベルなしテキストで事前学習（pre-training）し、少量のラベル付きデータで個別の課題に微調整（fine-tuning）する方式を発表した（後に GPT と呼ばれる最初のモデル）。一つの汎用モデルを、最小限の変更で多様な課題に使えると述べている。
- ラベル：事実
- 出典：Improving language understanding with unsupervised learning｜OpenAI｜OpenAI｜2018｜https://openai.com/index/language-unsupervised/

## R2-02
- 内容：Google の Devlin らは2018年10月11日に BERT を発表した。左右両方の文脈を使う双方向の事前学習を行い、出力層を一つ足すだけで11の言語処理課題で当時の最高成績を出した。
- ラベル：事実
- 出典：BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding｜Devlin, Chang, Lee, Toutanova｜arXiv:1810.04805｜2018｜https://arxiv.org/abs/1810.04805

## R2-03
- 内容：OpenAI は2019年2月14日に GPT-2（15億パラメータ）を発表した。約800万のウェブページ（約40GB）で学習し、悪用（偽ニュース、なりすまし、スパム）への懸念から、モデルを段階的に公開する方針を取った。
- ラベル：事実
- 出典：Better language models and their implications｜OpenAI｜OpenAI｜2019｜https://openai.com/index/better-language-models/

## R2-04
- 内容：Brown らは2020年5月に GPT-3（1750億パラメータ）を発表した。当時の密な（sparse でない）言語モデルの約10倍の規模で、追加の学習をせず、指示と数個の例を文章で与えるだけ（少数例学習、few-shot learning）で翻訳・質問応答などをこなした。一方で、少数例学習が苦手な課題があること、ウェブの大規模データで学習したことによる方法上の懸念（試験問題の混入など）も論文自身が認めている。
- ラベル：事実
- 出典：Language Models are Few-Shot Learners｜Brown ほか31名｜arXiv:2005.14165（NeurIPS 2020）｜2020｜https://arxiv.org/abs/2005.14165

## R2-05
- 内容：Kaplan ら（2020年1月）は、言語モデルの誤差（交差エントロピー損失）が、モデルの大きさ・データ量・学習の計算量に対してべき乗則（power law）に従って下がり、傾向が7桁以上にわたって続くことを示した。幅や深さなど構造の細部の影響は小さいとした。
- ラベル：理論（経験則）
- 出典：Scaling Laws for Neural Language Models｜Kaplan, McCandlish, Henighan, Brown ほか｜arXiv:2001.08361｜2020｜https://arxiv.org/abs/2001.08361v1

## R2-06
- 内容：Kaplan らは、限られた計算予算では「非常に大きなモデルを、比較的少ないデータで、収束前に止める」のが効率的だと結論した。これに対し Hoffmann ら（DeepMind、2022年3月）は400以上のモデルを学習して検証し、当時の大規模モデルの多くは学習不足であり、計算最適にはモデルの大きさとデータ量を同じ割合で増やすべきだとした。700億パラメータの Chinchilla は、同じ計算量で2800億パラメータの Gopher より4倍多いデータで学習し、Gopher・GPT-3・Megatron-Turing NLG（5300億）を多くの課題で上回った。
- ラベル：論争（決着の方向は Hoffmann 側が主流）
- 出典：Training Compute-Optimal Large Language Models｜Hoffmann ほか｜arXiv:2203.15556｜2022｜https://arxiv.org/abs/2203.15556 ／ Kaplan ほか 2020（R2-05 と同じ）

## R2-07
- 内容：Epoch AI の推計では、学習計算量の伸びが最も速いのは言語モデルで、2017年6月〜2024年5月の注目すべき言語モデルは年約9.5倍だった。ただし言語モデルの最前線は2020年半ば以降、年約5倍に減速した。
- ラベル：事実（推計）
- 出典：Training Compute of Frontier AI Models Grows by 4-5x per Year｜Jaime Sevilla, Edu Roldán｜Epoch AI｜2024｜https://epoch.ai/blog/training-compute-of-frontier-ai-models-grows-by-4-5x-per-year

## R2-08
- 内容：Ouyang ら（OpenAI、2022年3月）は、GPT-3 を (1) 人が書いた模範回答による教師あり微調整、(2) 人がモデルの回答を順位付けしたデータを使う人間のフィードバックによる強化学習（RLHF：Reinforcement Learning from Human Feedback）で調整し、InstructGPT とした。人による評価では、13億パラメータの InstructGPT の回答が、約100倍大きい1750億パラメータの GPT-3 の回答より好まれた。真実性が上がり有害な出力が減った一方、単純な誤りは残ると著者自身が述べている。
- ラベル：事実
- 出典：Training language models to follow instructions with human feedback｜Ouyang ほか｜arXiv:2203.02155（NeurIPS 2022）｜2022｜https://arxiv.org/abs/2203.02155v1

## R2-09
- 内容：「規模を大きくするだけでは、利用者の意図に沿うようにはならない」（大意）という問題意識が InstructGPT の出発点であり、事前学習で得た能力と、使える製品にするための事後学習（post-training）は別の工程である。
- ラベル：理論
- 出典：Ouyang ほか 2022（R2-08 と同じ）｜https://arxiv.org/abs/2203.02155v1

## R2-10
- 内容：OpenAI は2022年11月30日に ChatGPT を公開した。GPT-3.5 系のモデルを、InstructGPT と同じ基本方式（RLHF）で対話向けに調整したもので、Azure のスーパーコンピューターで学習した。公式発表自身が、もっともらしいが誤った答えを出す、言い回しの小さな違いに敏感、冗長、あいまいな質問を聞き返さずに推測する、といった限界を挙げていた。
- ラベル：事実
- 出典：Introducing ChatGPT｜OpenAI｜OpenAI｜2022｜https://openai.com/index/chatgpt/

## R2-11
- 内容：OpenAI の公式発表（2026年2月27日）によると、ChatGPT の週間利用者は9億人超、個人の有料会員は5000万人超、業務で使う有料ビジネス利用者は900万人超だった。2025年10月時点の公表値は週8億人だった（報道による）。
- ラベル：事実（企業の自己申告）
- 出典：Scaling AI for everyone｜OpenAI｜OpenAI｜2026｜https://openai.com/blog/scaling-ai-for-everyone ／ ChatGPT reaches 900M weekly active users｜Aisha Malik｜TechCrunch｜2026｜https://techcrunch.com/2026/02/27/chatgpt-reaches-900m-weekly-active-users

## R2-12
- 内容：Epoch AI（2024年5月）によると、注目すべきAIモデルの学習計算量は2010〜2024年5月に年約4.1倍（90%信頼区間3.7〜4.6倍）、最前線（その時点の計算量上位10）のモデルは年約5.3倍で伸びた。推奨する要約は「年4〜5倍」。年4倍は約6か月で倍増に相当する（Epoch 自身はこの換算を書いていない）。
- ラベル：事実（推計）
- 出典：Training Compute of Frontier AI Models Grows by 4-5x per Year｜Sevilla, Roldán｜Epoch AI｜2024｜https://epoch.ai/blog/training-compute-of-frontier-ai-models-grows-by-4-5x-per-year

## R2-13
- 内容：Epoch AI の傾向一覧（2026年11月5日更新）では、最前線の言語モデルの学習計算量は2020年以降年5倍（約5.2か月で倍増）、学習費用は年3.5倍（約7か月で倍増）。計算量上位5モデルの学習計算量は2020年以降約1万倍になった。
- ラベル：事実（推計）
- 出典：Trends in AI（Data on AI）｜Epoch AI｜Epoch AI｜2026（11月5日更新）｜https://epoch.ai/trends%23data

## R2-14
- 内容：同じ Epoch AI の一覧では、AIチップの1ドルあたり性能は2023年以降年49%（約1.7年で倍増）、GPU の1ワットあたり演算性能は2008年以降年34%（約2.4年で倍増）で伸びている。一方、四半期ごとに販売されるAIチップの合計計算能力は年2.5倍（約9か月で倍増）。
- ラベル：事実（推計）
- 出典：Trends in AI｜Epoch AI｜2026｜https://epoch.ai/trends%23data

## R2-15
- 内容：NVIDIA の2027会計年度第3四半期（2026年10月25日終了、11月17日発表）の売上高は1158億ドル（前年同期比103%増）、うちデータセンター部門が1076億ドル（同110%増）だった。第4四半期の見通しは1300億ドル±3%で、中国向けのデータセンター用演算製品の売上はゼロと仮定している。
- ラベル：事実
- 出典：NVIDIA Announces Financial Results for Third Quarter Fiscal 2027｜NVIDIA｜NVIDIA（投資家向け発表）｜2026｜https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/

## R2-16
- 内容：TSMC の2026年第3四半期（9月30日終了、10月15日発表）の売上高は1兆4942億台湾ドル（467.2億米ドル）。ウェハー売上のうち 2nm が8%、3nm が33%、5nm が28%、7nm が10%で、7nm 以下の先端技術が79%を占めた。第4四半期の見通しは523〜543億米ドル。
- ラベル：事実
- 出典：TSMC 3Q26 決算発表（Form 6-K）｜TSMC｜米国証券取引委員会（SEC EDGAR）｜2026｜https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000726/a3q26e_withguidancexfinal.htm

## R2-17
- 内容：Epoch AI の一覧（2026年11月）によると、世界のAI計算能力の71%を5つの大手クラウド事業者（ハイパースケーラー）が所有している。最大の既知のAIデータセンターは H100 換算で約150万個分（米メンフィスの Colossus 2）。1ギガワット級のAIデータセンターは建設に約2年、初期投資に約380億ドルかかると推計している。
- ラベル：事実（推計）
- 出典：Trends in AI｜Epoch AI｜2026｜https://epoch.ai/trends%23data

## R2-18
- 内容：AI Index 2026 によると、2025年の世界の企業によるAI投資は過去最高の5816.9億ドル（民間投資3446.6億ドル、M&A 2144.4億ドル）。国・地域別では米国2858.8億ドル、欧州209.2億ドル、中国124.1億ドル。
- ラベル：事実（推計）
- 出典：Economy｜The 2026 AI Index Report｜Stanford HAI｜2026｜https://hai.stanford.edu/ai-index/2026-ai-index-report/economy

## R2-19
- 内容：AI Index 2026 によると、2025年に発表された注目すべきAIモデル102件のうち、産業界が93件、学術界が2件（産業界の比率91.2%）。国別では米国59件、中国35件、韓国8件。
- ラベル：事実
- 出典：AI Index Report 2026, Chapter 1: Research and Development｜Stanford HAI｜2026｜https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_1_research_development.pdf

## R2-20
- 内容：AI Index 2025 が引用する Epoch AI の推計では、学習費用（クラウドのレンタル価格換算・インフレ調整）は GPT-4（2023）が約7900万ドル、Llama 3.1-405B（2024）が約1億7000万ドル。企業の開示が減り、推計は難しくなっている。
- ラベル：事実（推計）
- 出典：Artificial Intelligence Index Report 2025, Chapter 1｜Stanford HAI｜2025｜https://hai.stanford.edu/assets/files/hai_ai-index-report-2025_chapter1_final.pdf

## R2-21
- 内容：IEA によれば、大手テック企業の設備投資は2025年に4000億ドルを超え、2026年はさらに約75%増える見込み。データセンター投資は2025年に5500億ドルを超えた（前年比17%増）。
- ラベル：事実（推計）
- 出典：Key Questions on Energy and AI, Executive summary｜IEA｜IEA｜2026｜https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary ／ Powering Artificial Intelligence｜IEA｜IEA｜2026｜https://www.iea.org/files/cd360a30-aaef-43cd-84e6-a125c3a0bc67/PoweringArtificialIntelligence.pdf

## R2-22
- 内容：Common Crawl はウェブを2008年から定期的に収集し、ペタバイト単位の公開データとして配布している。GPT-2 のデータは Reddit のリンク先約800万ページ（R2-03）だった。
- ラベル：事実
- 出典：Overview｜Common Crawl Foundation｜Common Crawl｜2026（閲覧）｜https://commoncrawl.org/overview

## R2-23
- 内容：Villalobos ら（Epoch AI、2024年6月）は、品質と重複を調整した人間が書いた公開テキストの総量を約300兆トークン（90%信頼区間100兆〜1000兆）と推計し、これを使い切る時期を2026〜2032年（80%信頼区間）とした。計算最適な学習なら約2028年、5倍の over-training なら約2027年に使い切るとした。
- ラベル：仮説（予測）
- 出典：Will We Run Out of Data? Limits of LLM Scaling Based on Human-Generated Data｜Villalobos, Ho, Sevilla, Besiroglu, Heim, Hobbhahn｜Epoch AI｜2024｜https://epoch.ai/blog/will-we-run-out-of-data

## R2-24
- 内容：OpenAI は2024年9月12日、強化学習で訓練し、答える前に長い思考の連鎖（chain of thought）を内部で生成する o1 を発表した。学習時の計算と、推論時（考える時間）の計算の両方を増やすと性能が上がり続けるとした。数学競技 AIME 2024 では GPT-4o の平均約12%に対し、o1 は1回の解答で平均74%だった。
- ラベル：事実（企業の自己申告を含む）
- 出典：Learning to reason with LLMs｜OpenAI｜OpenAI｜2024｜https://openai.com/index/learning-to-reason-with-llms/

## R2-25
- 内容：DeepSeek-AI は2025年1月22日に DeepSeek-R1 を arXiv で公開し、2025年9月17日に査読を経て Nature（645巻633–638頁）に掲載された。人間が書いた推論の手本を使わず、正解に報酬を与える強化学習だけで、自己点検や検証といった推論の振る舞いが現れたと報告した。数学ベンチマークで R1-Zero が77.9%、R1 が79.8%。言語の混在、プロンプトへの敏感さ、ソフトウェア工学での改善の小ささを限界として挙げる。
- ラベル：事実
- 出典：DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning｜DeepSeek-AI（Guo ほか）｜Nature 645, 633–638｜2025｜https://arxiv.org/abs/2501.12948 ／ 人工知能：DeepSeek-R1 AIモデルの背後にある科学｜Nature ダイジェスト（Nature Asia）｜2025｜https://www.natureasia.com/ja-jp/research/highlight/15345

## R2-26
- 内容：Nature 論文の補足資料によれば、R1 自体の学習費用は約29.4万ドル相当で、土台の基盤モデルに約600万ドルかかった。主に NVIDIA H800（2023年に米国の輸出規制で中国への販売が禁じられたチップ）で学習した。2025年1月には OpenAI の出力を使って学習したとの疑い（蒸留）が報じられたが、DeepSeek は査読者に対し OpenAI の推論例を写して学んだのではないと回答した。ただし基盤モデルのウェブデータにAI生成文が含まれた可能性は認めている。
- ラベル：論争
- 出典：Secrets of Chinese AI Model DeepSeek Revealed in Landmark Paper｜著者名未確認｜Scientific American｜2025｜https://scientificamerican.com/article/secrets-of-chinese-ai-model-deepseek-revealed-in-landmark-paper

## R2-27
- 内容：2026年12月時点の主要各社の最新の公式発表は次のとおり。OpenAI：GPT-6 Astra（2026年9月に限定公開開始、12月11日まで更新。コンピューター操作の評価 OSWorld 2.0 で72.6%と自己申告）。Google：Gemini 4 Neon・Carbon・Hydrogen（2026年11月の発表まとめ、12月3日公開）。Anthropic：Claude Opus 5.6・Sonnet 5.6（2026年12月21日）。いずれも、コーディング、コンピューター操作、長時間の自律作業（エージェント）を主な売りにしている。
- ラベル：事実（性能は企業の自己申告）
- 出典：GPT-6 Astra: A new generation of intelligence｜OpenAI｜2026｜https://openai.com/index/gpt-6-astra/ ／ The latest AI news we announced in November 2026｜Google｜2026｜https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-november-2026/ ／ Introducing Claude Opus 5.6 and Claude Sonnet 5.6｜Anthropic｜2026｜https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6

## R2-28
- 内容：AI Index 2026 によると、コンピューター操作の評価 OSWorld の正答率は2024年の約5%から2025年に66.3%へ上がったが、人の基準（72.35%）にはまだ届かない。最も難しい問題集の一つ Humanity's Last Exam の正答率は1年で10%未満から38.3%に上がった。
- ラベル：事実
- 出典：The 2026 AI Index Report｜Stanford HAI｜2026｜https://hai.stanford.edu/ai-index/2026-ai-index-report ／ Chapter 2: Technical Performance｜https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf

## R2-29
- 内容：AI Index 2026 によると、AIを使う組織の割合は世界で2023年の55%から2025年の88%に上がった。生成AIは3年で普及率53%に達し、同じ段階のインターネットやパソコンより速い。
- ラベル：事実（調査に基づく推計）
- 出典：Economy｜The 2026 AI Index Report｜Stanford HAI｜2026｜https://hai.stanford.edu/ai-index/2026-ai-index-report/economy

## R2-30
- 内容：IEA "Energy and AI"（2025年）の推計では、世界のデータセンターの電力消費は2024年に約415TWh（世界の電力消費の約1.5%）で、基本ケースでは2030年に約945TWh（3%弱）へ倍増する。2030年までの増加の約8割は米国と中国による。AI向けの高速サーバーの電力は年約30%伸びる。
- ラベル：事実（2024年値は推計）／仮説（2030年は予測）
- 出典：Energy demand from AI｜IEA｜IEA｜2025｜https://iea.org/reports/energy-and-ai/energy-demand-from-ai

## R2-31
- 内容：IEA の2026年の更新（Key Questions on Energy and AI）では、データセンターの電力消費は2025年に485TWh（前年比17%増、うちAI向けは50%増）で、2030年に約950TWh（世界の電力需要の約3%）へ倍増する見通し。AI向けデータセンターの消費は2025〜2030年に3倍になる。送電網への接続、機器、チップ供給のボトルネックが、より急激なシナリオの可能性を下げているとする。
- ラベル：事実（2025年値は推計）／仮説（予測）
- 出典：Key Questions on Energy and AI, Executive summary｜IEA｜IEA｜2026｜https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary

## R2-32
- 内容：IEA "Powering Artificial Intelligence"（2026年、フランス G7 議長国向け）によると、データセンターは2025年の先進国の電力需要増加の20%超を占めた。北バージニア、テキサス（ERCOT）、フィンランドなどでは送電網への接続待ちが現在の最大負荷を上回り、データセンターは2〜3年で建つが送電網の増強はそれよりずっと長くかかる。米国の州・地方政府が2026年前半に導入したデータセンターの一時停止措置は、2025年通年の約5倍に上った。
- ラベル：事実
- 出典：Powering Artificial Intelligence｜IEA｜IEA｜2026｜https://www.iea.org/files/cd360a30-aaef-43cd-84e6-a125c3a0bc67/PoweringArtificialIntelligence.pdf

## R2-33
- 内容：OpenAI の Kalai ら（2025年9月5日）は、言語モデルが作話（hallucination：もっともらしい誤りを自信をもって述べること）をする理由として、(1) 事前学習は正しい例から次の語を予測するだけなので、誕生日のような規則性のない低頻度の事実は原理的に予測しにくい、(2) 正答率だけで採点する評価が「分からない」と答えるより当てずっぽうを有利にする、を挙げた。対策として、自信のある誤りを重く減点し、適切な「分からない」に部分点を与えるよう主要な評価を改めるべきだとした。
- ラベル：理論
- 出典：Why language models hallucinate｜Kalai, Vempala, Nachum ほか｜OpenAI｜2025｜https://openai.com/index/why-language-models-hallucinate/

## R2-34
- 内容：AI Index 2026 は、何年も難しいはずの評価が数か月で飽和すること、試験問題が学習データに混入すること（汚染、contamination）で得点が水増しされうること、第三者の評価で開発元の公表値より低い結果が出た例があることを指摘している。代表的なベンチマークでも無効な問題の割合が MMLU 数学の2%から GSM8K の42%まであるとする。
- ラベル：事実
- 出典：AI Index Report 2026, Chapter 2: Technical Performance｜Stanford HAI｜2026｜https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf

## R2-35
- 内容：最前線の閉じたモデルと、重み公開（open-weight）の最上位モデルの性能差は、AI Index 2026 によると3.3%（2024年8月の0.5%から拡大）。
- ラベル：事実
- 出典：AI Index Report 2026, Chapter 2｜Stanford HAI｜2026｜https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf

## R2-36
- 内容：学習計算量の伸び（年4〜5倍）は、チップ効率の伸び（年数十%）を大きく上回っており、その差は支出と台数の増加で埋められている。したがって2020年代の生成AIの発展は、技術的発見だけでなく、スケーリング則を根拠にした資本の大量投入（産業界への集中）によって加速された。
- ラベル：理論（複数資料からの推論）
- 出典：Epoch AI Trends（https://epoch.ai/trends%23data）、Kaplan ほか 2020（https://arxiv.org/abs/2001.08361v1）、AI Index 2026 Chapter 1（https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_1_research_development.pdf）

## R2-37
- 内容：ChatGPT の普及は、新しい基盤モデルの発明ではなく、既存の GPT-3.5 系モデルに RLHF で対話調整を施し、無料の対話画面で公開したことによる。2020年の GPT-3 の能力と2022年の爆発的普及の間の差は、主に「使い方（インターフェース）と調整」にあった。
- ラベル：理論（解釈）
- 出典：Introducing ChatGPT｜OpenAI｜2022｜https://openai.com/index/chatgpt/ ／ Ouyang ほか 2022｜https://arxiv.org/abs/2203.02155v1

## R2-38
- 内容：2024年以降、制約の重心は「アルゴリズムとチップ」から「電力・送電網・データ・資本の回収」に移りつつある。IEA は送電網・機器・チップのボトルネックを挙げ、Epoch AI は公開テキストの枯渇を2026〜2032年と予測し、IEA は投資計画のすべては実現しないと述べている。
- ラベル：仮説
- 出典：IEA Key Questions on Energy and AI（https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary）、IEA Powering Artificial Intelligence（https://www.iea.org/files/cd360a30-aaef-43cd-84e6-a125c3a0bc67/PoweringArtificialIntelligence.pdf）、Villalobos ほか 2024（https://epoch.ai/blog/will-we-run-out-of-data）

## R3-21
- 内容：日本の「人工知能関連技術の研究開発及び活用の推進に関する法律」（令和7年法律第53号、いわゆるAI推進法）は2025年6月4日に公布・一部施行され、AI基本計画（第3章）とAI戦略本部（第4章）を含めて2025年9月1日に全面施行された。AI戦略本部の初会合は9月12日。条文に罰則規定はなく、国が不正利用事案を調査・分析し、事業者に指導・助言・情報提供を行う枠組み（第16条）。
- ラベル：事実
- 出典：AI法 全面施行 －次なるフェーズへ－｜内閣府｜2025-10-03｜https://www.cao.go.jp/press/new_wave/20251003.html ／ 法令本文（令和七年法律第五十三号）｜elaws.jp（e-Gov法令データの表示サイト）｜https://elaws.jp/view/507AC0000000053

## R3-22
- 内容：日本初の「人工知能基本計画」は2025年12月23日に閣議決定され、2026年7月14日に第Ⅱ期計画（副題「日本ＡＸ、より強く、より豊かに」）が閣議決定された。「世界で最もAIを開発・活用しやすい国」を掲げ、計画は当面毎年変更するとしている。また、AI戦略本部は2025年12月19日に「人工知能関連技術の研究開発及び活用の適正性確保に関する指針」を決定した。
- ラベル：事実
- 出典：人工知能基本計画 ～日本ＡＸ、より強く、より豊かに～（令和8年7月14日閣議決定）｜内閣府｜2026｜https://www8.cao.go.jp/cstp/ai/ai_plan/aiplan_20260714.pdf ／ 人工知能基本計画（令和7年12月23日閣議決定）｜内閣府｜https://www8.cao.go.jp/cstp/ai/ai_plan/aiplan_20251223.pdf（表題のみ検索結果で確認）／ 適正性確保に関する指針｜内閣府｜https://www8.cao.go.jp/cstp/ai/ai_guideline/ai_guideline.html

## R3-23
- 内容：米国では2025年1月23日の大統領令14179「AIにおける米国の主導の障壁の除去」が前政権の方針を取り消し、2025年12月11日の大統領令14365「AIの国家政策枠組みの確保」が、州のAI法に対抗する方針を示した。内容は、司法長官によるAI訴訟タスクフォースの設置（30日以内）、商務長官による「負担の大きい」州法の評価（90日以内）、ブロードバンド補助金（BEAD）の一部を条件にすること、FCC・FTCの措置、州法に優先する連邦法の立案（子どもの安全などは除外）。
- ラベル：事実
- 出典：Executive Order 14365—Ensuring a National Policy Framework for Artificial Intelligence｜Executive Office of the President｜Federal Register Vol. 90, No. 239, pp. 58499–58501（2025-12-16）｜https://www.federalregister.gov/documents/full_text/text/2025/12/16/2025-23092.txt

## R3-24
- 内容：2026年10月時点で、州のAI法を連邦が無効化する（専占：preemption）法律は成立していない。2025年7月1日、上院は州AI法の10年凍結条項を99対1で予算法案から削除した。EO 14365が90日以内に求めた商務省の州法評価は、2026年10月中旬時点で未公表と報告されている。連邦の動きとしては、2026年4月に司法省がコロラド州AI法をめぐるxAIの訴訟に参加し、4月27日に執行停止の合意が成立した例がある。
- ラベル：事実
- 出典：United States AI Policy 50-State Tracker｜Center for Assurance Research and Engineering（George Mason University）｜2026-10-21更新｜https://care.gmu.edu/state-ai-policy-a-50-state-tracker/

## R3-25
- 内容：中国の「生成式人工智能服務管理暫行弁法」は国家インターネット情報弁公室など7部門が2023年7月10日に公布し、2023年8月15日に施行。社会主義核心価値観の堅持、合法な出所の学習データ、生成物への表示、世論に影響しうるサービスの安全評価とアルゴリズム届出などを求める。
- ラベル：事実
- 出典：生成式人工智能服务管理暂行办法｜国家互联网信息办公室ほか7部門｜2023｜https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm

## R3-26
- 内容：広島AIプロセスは2023年5月のG7広島サミットで創設が指示され、2023年10月30日のG7首脳声明で高度なAIシステムの開発者向けの国際指針と国際行動規範が公表され、2023年12月に「広島AIプロセス包括的政策枠組み」が取りまとめられた。
- ラベル：事実
- 出典：令和6年版 情報通信白書「広島AIプロセス」｜総務省｜2024｜https://www.soumu.go.jp/johotsusintokei/whitepaper/ja/r06/html/nd142110.html

## R3-27
- 内容：国連総会は2025年8月26日、決議 A/RES/79/325 をコンセンサスで採択し、「AIに関する独立国際科学パネル」と「AIガバナンスに関するグローバル対話」を設けた。パネルの40人の委員は2026年2月に総会が任命し、3月3日の初会合で共同議長を選出。パネルは軍事以外の分野のAIの機会・リスク・影響について年次報告を作り、グローバル対話で報告する。第1回グローバル対話は2026年7月6〜7日にジュネーブで開かれた。
- ラベル：事実
- 出典：Independent International Scientific Panel on AI – FAQ｜United Nations｜2026｜https://www.un.org/independent-international-scientific-panel-ai/en/faq

## R3-28
- 内容：米国の Bartz v. Anthropic で、Alsup 判事は2025年6月、合法に購入した書籍でAIを学習させることはフェアユースになりうるが、海賊版から恒久的な中央ライブラリを作ることはフェアユースではないと判断した。その後の集団訴訟の和解（15億ドル、約40万冊超、1冊約3,000ドル）は2026年7月に連邦地裁（Martínez-Olguín 判事）が最終承認した。著作権の和解として過去最大とされる。
- ラベル：事実
- 出典：Judge approves record $1.5 billion settlement involving Anthropic｜JURIST｜2026-07｜https://www.jurist.org/news/2026/07/judge-approves-record-1-5-billion-settlement-involving-anthropic/

## R3-29
- 内容：米国第3巡回区控訴裁判所は2026年9月（9月29日付、公表30日）、Thomson Reuters v. Ross Intelligence で、Westlaw の判例要旨（ヘッドノート）を法律調査AIの学習に使ったことはフェアユースではないとする地裁判断を支持した。裁判所は、Ross のAIは独自の表現を「生成できない」点で、生成AIの学習を扱った Bartz 等の判断と区別した。
- ラベル：事実
- 出典：Thomson Reuters Enterprise Centre GmbH v. Ross Intelligence Inc., No. 25-2153（3d Cir. 2026）判決文｜Courthouse News 掲載のPDF｜https://www.courthousenews.com/wp-content/uploads/2026/09/opinion-thomson-reuters-v-ross-intelligence-ai-third-circuit-affirm-partial-summary-judgment.pdf

## R3-30
- 内容：英国の Getty Images v. Stability AI では、高等法院（2025年11月4日、[2025] EWHC 2863 (Ch)）で、学習が英国内で行われた証拠がないため学習に関する請求は取り下げられた。控訴院（2026年12月10日、[2026] EWCA Civ 1599、Arnold 判事ら3名）は Getty の控訴を全員一致で棄却した。「侵害複製物」であるには作品の全部または実質的部分の複製を含む必要があり、モデルの重みはそれに当たらない（原審を維持）、また英国著作権法の「物品（article）」は有体物に限られる、と判断した。
- ラベル：事実
- 出典：Getty Images v Stability AI [2026] EWCA Civ 1599｜Court of Appeal (England and Wales)｜The National Archives Find Case Law｜2026-12-10｜https://caselaw.nationalarchives.gov.uk/ewca/civ/2026/1599?court=ewca%2Fciv ／ 原審判決 [2025] EWHC 2863 (Ch)｜Judiciary UK｜https://www.judiciary.uk/wp-content/uploads/2025/11/Getty-Images-v-Stability-AI.pdf ／ 解説：Getty Images v Stability AI: Court of Appeal dismisses Getty's appeal｜Burges Salmon｜2026-12｜https://www.burges-salmon.com/articles/102ofa3/getty-images-v-stability-ai-court-of-appeal-dismisses-gettys-appeal

## R3-31
- 内容：New York Times ほか対 OpenAI・Microsoft の訴訟（米国、統合事件 In re OpenAI）は、2026年12月時点でフェアユースについての判断は出ておらず、略式判決の申立てが係属中と報じられている。第3巡回区の Ross 判決は、同事件で米司法省が示した懸念に言及している。
- ラベル：事実（係属中であること）
- 出典：AI Copyright Lawsuits 2027｜Lawyer Monthly｜2026-12｜https://lawyer-monthly.com/2026/12/ai-copyright-lawsuits-2027 ／ R3-29 の判決文

## R3-32
- 内容：日本の著作権法30条の4は、思想・感情の「享受」を目的としない利用（情報解析など）を原則として許諾なしに認める。文化庁の文化審議会著作権分科会法制度小委員会「AIと著作権に関する考え方について」（2024年3月15日）は、AI学習は原則として非享受目的に当たるが、(1) 学習データの創作的表現を出力させる目的の追加学習など享受目的が併存する場合、(2) 有料データベースの回避など著作権者の利益を不当に害する場合は例外になりうる、作風の模倣自体は侵害ではない、と整理した。法的拘束力はない。
- ラベル：事実（条文と文書の内容）／論争（解釈の境界）
- 出典：AIと著作権に関する考え方について｜文化審議会著作権分科会法制度小委員会（文化庁）｜2024-03-15｜https://www.bunka.go.jp/seisaku/bunkashingikai/chosakuken/hoseido/r05_07/pdf/94021801_03.pdf

## R3-33
- 内容：TIME誌（2023年1月18日）は、OpenAI が委託した Sama 社のケニアの作業者が、暴力・ヘイト・性的虐待を描く文章に有害性のラベルを付け、ChatGPT の有害表現検出器の学習データを作っていたと報じた。手取りは時給約1.32〜2ドル（OpenAIがSamaに払った契約単価は時給12.50ドル）、面談した4人全員が精神的な傷を訴えた。Sama は時給1.46〜3.74ドル（税引後）で個別カウンセリングもあったと反論。
- ラベル：事実（報道された内容）
- 出典：Exclusive: OpenAI Used Kenyan Workers on Less Than $2 Per Hour to Make ChatGPT Less Toxic｜Billy Perrigo｜TIME｜2023-01-18｜https://time.com/6247678/openai-chatgpt-kenya-workers/

## R3-34
- 内容：ケニアの控訴院は2024年9月20日、Meta の下請け Sama に雇われたコンテンツ・モデレーター180人超の大量解雇などをめぐり、Meta をケニアで訴えることができるとする労働裁判所の判断を支持した。原告は、組合結成の試みの後の不当解雇、精神的支援の欠如、月約6万ケニア・シリング（約414ドル）の賃金などを訴え、16億ドルの補償を求めている。
- ラベル：事実
- 出典：Meta Loses Appeal in Kenya, Set to Face Lawsuit Over Mass Moderator Firings｜tech-ish｜2024-09-20｜https://tech-ish.com/2024/09/20/meta-facebook-sama-court-of-appeal/

## R3-35
- 内容：ILO の「世界の雇用と社会の見通し2021」は、デジタル労働プラットフォームが過去10年で5倍に増えたこと、オンラインのプラットフォーム労働者の半数は時給2ドル未満であること、南の国々で外注のオンライン作業を行う労働者は先進国の同業者より稼ぎが少ないことを報告した（約12,000人の労働者と85企業の代表への調査・面接）。
- ラベル：事実
- 出典：Digital platform workers need more protection（WESO 2021 の発表）｜International Labour Organization｜2021-02-23｜https://www.ilo.org/global/about-the-ilo/newsroom/news/WCMS_771909/lang--en/index.htm

## R3-36
- 内容：米国は2022年10月、先端の論理チップと製造装置の対中輸出を規制し（Nvidia は性能を落とした A800・H800 で対応）、2023年10月に性能基準を厳格化（Nvidia は H20 で対応）、2024年12月に製造装置と高帯域メモリ（HBM）へ拡大、2025年1月に世界全体を三層に分ける「AI拡散規則」を出した。トランプ政権は2025年5月にAI拡散規則の撤回を表明、2025年4月にH20を許可制にした後、8月には売上の15%を政府に納める条件でH20等の対中販売を認め、12月8日には売上の25%を条件にH200の販売を認めると表明した。2026年1月、商務省産業安全保障局（BIS）は対中許可の審査方針を「原則不許可」から「個別審査」に改めた。一方で中国側が輸入を認めず、H200の対中出荷は2026年11月時点でも滞っていると報じられる。
- ラベル：事実
- 出典：U.S. Export Controls and China: Advanced Semiconductors（R48642）｜Congressional Research Service｜2026-12-11更新｜https://www.everycrsreport.com/reports/R48642.html ／ Revision to License Review Policy for Advanced Computing Commodities｜BIS｜Federal Register 2026-01-15｜https://www.federalregister.gov/documents/2026/01/15/2026-00789/revision-to-license-review-policy-for-advanced-computing-commodities（表題のみ確認）

## R3-37
- 内容：BIS は2026年11月19日、「先端半導体への遠隔アクセスへの対処」と題する暫定最終規則を官報掲載と同時に施行した。海外のデータセンターを通じて中国など懸念国（D:5国・マカオ）に本社を置く企業へ一定規模（合計TPP 1,200万超）の計算能力を提供するには許可が必要になり、インドネシア・マレーシア・シンガポール・タイ・ブラジルへの先端計算品の輸出も許可制にした。同時に、バイデン政権のAI拡散規則を正式に撤回した（モデル重みの規制も削除）。意見募集は2027年1月19日まで。
- ラベル：事実
- 出典：Remote Access Rule Frequently Asked Questions｜Bureau of Industry and Security, U.S. Department of Commerce｜2026-12-01更新｜https://www.bis.gov/media/documents/faq-12.1.2026.pdf ／ BIS Issues Interim Final Rule Restricting Remote Access to Advanced Semiconductors…｜Akin Gump｜2026-11｜https://www.akingump.com/en/insights/alerts/bis-issues-interim-final-rule-restricting-remote-access-to-advanced-semiconductors-adding-five-countries-to-advanced-computing-license-requirements-and-formally-rescinding-ai-diffusion-rule

## R3-38
- 内容：グテーレス事務総長の任期は2026年12月31日に終わるが、安全保障理事会は7月以降11回の投票でも後任に合意できず、常任理事国5か国すべての支持を得た候補はいなかった。安保理は2026年12月21日に、国連事務次長（管理戦略・政策・コンプライアンス担当）のキャサリン・ポラード氏（ガイアナ出身）を「暫定（caretaker）事務総長」とする決議を採択し、総会は12月23日に任命した。任期は2027年1月1日〜2月28日の2か月で、同氏は正式な後任の候補とはされない。暫定の指導者の選出は1961年以来で、国連を率いる初の女性となる。正式な後任の選出は継続中。
- ラベル：事実
- 出典：UN General Assembly appoints Catherine Pollard as Caretaker Secretary-General｜UN News｜2026-12-23｜https://news.un.org/en/story/2026/12/1169065 ／ General Assembly, 54th Meeting (resumed) 23 December 2026（予定告知）｜UN Press｜https://press.un.org/en/blog/ga12821 ／ UN appoints Catherine Pollard as interim secretary-general｜Euronews｜2026-12-23｜https://www.euronews.com/2026/12/23/un-appoints-catherine-pollard-as-interim-secretary-general

## R3-39
- 内容：2026年12月15日時点で、ナミビアとドイツの共同宣言（1904〜08年のジェノサイドの承認と和解）は未署名。ナミビア政府によると、修正案は司法長官室の審査中で、その後国民議会に諮り、両国が「合意する日に」署名する。修正点は補償額、支払期間、「贈与（grant）」という語、最終的解決とするか否か、ディアスポラの除外など。補償事業を運営する特別目的事業体（SPV）を置く案。11月には伝統的指導者が12月までの妥結を求めていた。
- ラベル：事実
- 出典：State vows fair genocide reparations for all｜Loide Jason｜New Era｜2026-12-15｜https://neweralive.na/state-vows-fair-genocide-reparations-for-all/ ／ Namibia, Germany urged to seal genocide reparations deal｜Xinhua｜2026-11-07｜https://english.news.cn/africa/20261107/c9a2681c7a8d457c99c600057354e752/c.html

## R3-40
- 内容：フランス国民議会は2026年12月3日、「奴隷貿易と奴隷制から生じた損害の賠償に関する法律案」を第一読会で可決した（賛成134・反対0・棄権49。RNは棄権）。内容は、(1) 2001年のトビラ法の人道に対する罪へのフランスの関与による損害と賠償の方法を検討する有識者委員会（18か月以内に報告）、(2) 1825年の「独立賠償金」1億5千万金フランについてフランスがハイチに負う額と返還の方法を検討する仏・ハイチの専門家委員会、(3) 1685〜1946年に奴隷を収容した不動産の一覧についての政府報告。元老院での審議前で、法律としては未成立。仏・ハイチ合同歴史家委員会（2025年4月17日にマクロン大統領が発表）の勧告は、12月3日の審議時点で「まだ知られていない」とされ、最終報告の提出は確認できなかった。
- ラベル：事実
- 出典：Texte adopté n° 387（provisoire）｜Assemblée nationale｜2026-12-03｜https://www.assemblee-nationale.fr/dyn/17/textes/l17t0387_texte-adopte-provisoire.pdf ／ Réparations de l'esclavage : l'Assemblée vote, le RN s'abstient｜NosParlementaires｜2026-12｜https://nosparlementaires.fr/actualites/reparations-esclavage-assemblee-vote-rn-abstention-haiti ／ Tension et flou autour des travaux du CNHRR et de la Commission franco-haïtienne｜Le Nouvelliste｜2026-02-11｜https://lenouvelliste.com/article/264170/tension-et-flou-autour-des-travaux-du-cnhrr-et-de-la-commission-franco-haitienne

## C-12
- 対象の主張：「AGI（汎用人工知能）は間もなく来る」という予測（企業の経営者や一部の研究者）を、教材が年表の延長として扱う危険。
- 反論・別の見方：(1) 2,778人のAI研究者への調査（Grace ら、2023年実施）では、「機械があらゆる課題で人間を上回る」確率が50%になる年の集計値は2047年で、前年の調査より13年早まった。予測は1年で大きく動き、個人間の幅も極めて大きい。(2) ミッチェル（2021）は、AIは1950年代から楽観と失望を繰り返し、自動運転や家事ロボットなど約束された技術が予想よりずっと難しかったことを挙げ、研究者の過信の原因を知能の理解の不足に求めた。(3) ナラヤナンとカプール（2025）は、AIを「超知能」ではなく電気のような「普通の技術」とみなし、発明・製品化・普及は別の速度で進み、社会への影響は数十年かけて現れると論じる。
- 支持の程度：AGIの時期は**未知**。研究者の分布は割れており、どちらの側も少数意見ではない。
- 出典：Thousands of AI Authors on the Future of AI｜K. Grace ほか｜arXiv:2401.02843（のち JAIR）｜2024｜https://arxiv.org/abs/2401.02843 ／ Why AI is Harder Than We Think｜Melanie Mitchell｜arXiv:2104.12871｜2021｜https://arxiv.org/abs/2104.12871 ／ AI as Normal Technology｜A. Narayanan, S. Kapoor｜Knight First Amendment Institute at Columbia University｜2025-04-15｜https://knightcolumbia.org/research/ai-as-normal-technology
- ラベル：予測／未知

## C-13
- 対象の主張：逆方向の過小評価：「LLMはただの自動補完／確率的オウムにすぎない」（R3-08 の Bender ら）を結論として扱うこと。
- 反論・別の見方：(1) 自然言語処理の研究者を対象にした調査（Michael ら、ACL 2023、2022年実施）では、言語モデルが言語を「理解」しうるかについて回答がほぼ半々に割れた。同じ調査で、研究者たちは「規模拡大で現実の問題が解ける」と信じる同業者の割合を大きく過大評価していた。(2) ミッチェルとクラカウアー（PNAS 2023）は、論争を両側から整理し、「理解」には複数の様式があり得るとして新しい知能の科学を提案する。(3) R3-09（Othello の内部表現）と R3-10（世界モデルの厳しい評価）は、内部表現の有無が実証的に調べられる問いになってきたことを示す。「次の語の予測」という**学習目標**と、その結果として内部に何が形成されるかは別の問題。
- 支持の程度：論争（研究者の意見はほぼ二分）。
- 出典：What Do NLP Researchers Believe? Results of the NLP Community Metasurvey｜J. Michael ほか｜ACL 2023, pp.16334–16368｜2023｜https://aclanthology.org/2023.acl-long.903 ／ The Debate Over Understanding in AI's Large Language Models｜M. Mitchell, D. C. Krakauer｜PNAS（DOI 10.1073/pnas.2215907120）｜2023｜https://arxiv.org/abs/2210.13966
- ラベル：論争

## C-14
- 対象の主張：「理解」「推論」「知識」「考える」「幻覚」という語を、教材の地の文でそのまま使うこと（plan の新規ノード con.reasoning-models、con.hallucination、con.understanding-debate の名称を含む）。
- 反論・別の見方：(1) シャナハン（DeepMind／インペリアル・カレッジ）は、LLMが人間の言語をうまく真似るほど擬人化が強まり、「知っている」「信じている」「考える」などの語がそれを悪化させると論じ、仕組みに立ち返る言い方を勧める。(2) ヒックスらは、LLMの誤りを「幻覚」と呼ぶのは誤解を招き、出力の真偽に「無関心」である点でフランクファートの意味での「ブルシット（でたらめ）」と呼ぶほうが正確だと論じた（『倫理と情報技術』26巻）。「幻覚」は知覚の誤りを連想させ、普段は正しく見ているという含意を持つ。(3) ミッチェル（2021）も研究者の過信を生む「4つの誤謬」を論じている（C-12。ただし語の擬人化がその一つかは全文を確認できておらず、本書では根拠に使わない）。
- 支持の程度：語の擬人化への注意は研究者の間で広く共有（理論）。代替語（「ブルシット」「作話」）の採否は論争。
- 出典：Talking About Large Language Models｜Murray Shanahan｜arXiv:2212.03551（のち Communications of the ACM 2024）｜2022｜https://arxiv.org/abs/2212.03551 ／ ChatGPT is bullshit｜M. T. Hicks, J. Humphries, J. Slater｜Ethics and Information Technology 26, 38｜2024｜https://eprints.gla.ac.uk/327588/ 
- ラベル：理論（擬人化の効果）／論争（用語の選択）

## C-15
- 対象の主張：「普及の決め手は人の指示に従う調整（RLHF）」（R2 §0、R2-37）。RLHFを技術の工夫として描く書き方。
- 反論・別の見方：RLHF と安全化の工程は、人間の判断（評価・ラベル付け）という**労働**に依存する。R3-33（TIME：ケニアの作業者が有害な文章にラベルを付けた）と R3-35（ILO：オンラインのプラットフォーム労働者の低賃金）がそれを示す。クロフォードはAIを、鉱物・低賃金の情報労働・データの「採取（extraction）」の技術として描き、「人工でもなく、特に知的でもない」という見方を紹介している。
- 支持の程度：データ労働の存在と労働条件の問題は事実（報道・ILO）。「採取産業」という全体の枠組みは批判的研究の一つの立場（理論・規範を含む）。
- 出典：Atlas of AI｜Kate Crawford｜Yale University Press｜2021｜https://yalebooks.yale.edu/9780300264630/atlas-of-ai ／ R3-33〜35 の出典
- ラベル：事実（労働の存在）／規範（評価）

## C-16
- 対象の主張：見えにくい代価としての電力（R2-30〜32、IEA）。水と資源の扱いが手薄。
- 反論・別の見方：リーら（カリフォルニア大学リバーサイド校など）は、AIの需要が2027年に世界で42〜66億立方メートルの取水を占め得ると推計し、GPT-3 の学習で米国のデータセンターで約70万リットルの淡水が直接蒸発し得たと見積もった（Communications of the ACM 採録）。電力だけでなく、冷却水・発電に伴う水、半導体製造の資源も代価に含まれる。
- 支持の程度：推計は前提（立地・冷却方式・発電構成）に強く依存し、幅が大きい。企業の公表データが不足しているため不確実性が高い（仮説〜理論）。
- 出典：Making AI Less "Thirsty": Uncovering and Addressing the Secret Water Footprint of AI Models｜P. Li, J. Yang, M. A. Islam, S. Ren｜arXiv:2304.03271（v5 2025-03-26、Communications of the ACM 採録）｜2023–2025｜https://arxiv.org/abs/2304.03271
- ラベル：仮説（推計）

## C-17
- 対象の主張：計算資源の集中を「加速要因」として中立に書くこと（R2 §0「加速要因：GPU・先端半導体の供給、クラウド、巨額の民間投資」、R2-21）。
- 反論・別の見方：AI Now Institute（2023）は、計算資源がサプライチェーンの複数の地点で1社または少数社に握られている（NVIDIA のチップと CUDA、TSMC の製造、ASML の装置、AWS・Google Cloud・Azure のクラウド）と整理し、その帰結としてクラウドへの囲い込み、依存する事業者からの利益の吸い上げ、単一障害点、環境負荷、輸出規制をめぐる地政学的対立を挙げる。規模の拡大を競う構造そのものが資本の大きい既存企業に有利に働く、という指摘。
- 支持の程度：集中の事実は広く確認（R2-17・18 の決算・AI Index と整合）。政策提言（クラウドとチップの分離など）は規範的主張で、反対論（規模の経済・研究投資の原資）もある。
- 出典：Computational Power and AI｜Jai Vipra, Sarah Myers West｜AI Now Institute｜2023-09-27｜https://ainowinstitute.org/publications/compute-and-ai
- ラベル：事実（集中）／規範（是正策）

## C-18
- 対象の主張：生産性への効果の推計（R3-13〜17：Eloundou ら、Brynjolfsson ら +15%、Acemoglu の控えめな推計、デンマークの「精度の高いゼロ」）。
- 反論・別の見方：推計の割れ方には、測っている**単位**の違いが大きい。(1) BCGのコンサルタント758人の事前登録実験（Dell'Acqua ら、Organization Science 2026）では、AIの得意な範囲（「ギザギザの最前線」の内側）の課題では12.2%多くの課題を25.1%速く高品質にこなしたが、外側の課題では正答率が19ポイント下がった。(2) METR の無作為化比較試験（2025年初め）では、熟練したオープンソース開発者16人が246件の課題で、AIを使うと19%**遅く**なったのに、本人たちは20%速くなったと感じていた。2026年2月の追跡（2025年末の道具）では推計は高速化に転じたが、信頼区間がゼロをまたぎ、AIなしでの作業を拒む参加者が増えるなど選択の偏りが大きく、METR 自身がデータを「信頼できない」としている。
- 支持の程度：課題・経験・時期によって効果が正にも負にもなること自体は複数の実験で支持（理論）。経済全体への効果は**未知**。
- 出典：Navigating the Jagged Technological Frontier｜F. Dell'Acqua, E. McFowland, E. Mollick ほか｜Organization Science 37(2)｜2026｜https://pubsonline.informs.org/doi/full/10.1287/orsc.2025.21838 ／ Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity｜METR｜METR｜2025-07-10｜https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ ／ （追跡）METR｜2026-02-24｜https://metr.org/blog/2026-02-24-uplift-update/
- ラベル：理論（課題依存）／未知（マクロ効果）

## C-19
- 対象の主張：生産性の議論と「良い／悪い」の評価が混ざること（R3-13〜17、qq.0015）。
- 反論・別の見方：「生産性が上がる」ことと「社会にとって良い」ことは別の問いである。ナラヤナンとカプールは、影響は制度の変化の速度に左右され、どう扱うべきかは処方（規範）の問題だと明示的に分けている（C-12）。AI Now は、効率の向上が集中と依存を通じて少数者に利益を集める可能性を論じる（C-17）。経験の浅い労働者ほど恩恵が大きいという結果（R3-14）は「格差縮小」とも「熟練の価値の低下」とも読める。どちらを「良い」とするかは価値判断。
- 支持の程度：事実と価値の区別は社会科学の方法論上の基本（R1-04 と整合）。
- 出典：Narayanan & Kapoor 2025（C-12）／AI Now 2023（C-17）／R3-14 の出典
- ラベル：規範（評価）／事実（測定値）

## C-20
- 対象の主張：学問の地図の中で、人文学・芸術を「生成AIの合流点」や「学習データの源」として位置づける書き方（plan の補助の問い1「生成AIはどの学問の合流点か」）。品質基準10に関わる。
- 反論・別の見方：ヴァラー（『AIの鏡』Oxford University Press 2024）は、AIは過去のデータから作られた人類の「鏡」であり、過去の偏りや型を繰り返す傾向があると論じる。最大の脅威は機械の支配ではなく、人間が自分の主体性・創造性・ケアの能力を忘れ、AIを「自分が何者か」の権威とみなすことだ、とする。この見方では、人文学・芸術は AI の材料ではなく、AI を評価し、人間が何を望むかを決める側の営みである。歴史学（R1-03）が史料批判を通じて知る方法そのものは、AIの出力を検証する方法でもある。
- 支持の程度：人文学の固有の価値を擁護する立場は人文学で広く共有。ヴァラーの具体的な処方（「共同の英雄的な事業」など）は一つの立場。
- 出典：The AI Mirror（書評）｜Jasmine McNealy（評者）／Shannon Vallor（著者）｜Stanford Social Innovation Review（書籍は Oxford University Press 2024）｜2024–2025｜https://ssir.org/books/reviews/entry/the-ai-mirror-shannon-vallor
- ラベル：規範

## C-21
- 対象の主張：生成AIの限界を主に「作話・評価の難しさ」として技術的に描く書き方（R2-33〜35）。
- 反論・別の見方：AAAI 会長パネル調査では、回答者の79%が「AIの能力についての現在の世間の認識は研究の実態と一致しない」とし、ずれがあるとした人の90%がそれが研究の妨げになっていると答え、そのうち74%は研究の方向が誇大な期待（hype）に引っ張られているとした。つまり「評価の難しさ」は技術の問題であると同時に、宣伝・投資・報道という社会の問題でもある。
- 支持の程度：学会員調査として事実。解釈（どの程度の誇張か）は論争。
- 出典：AAAI 2025 Presidential Panel（C-01 の出典、報告書PDF の写しで数値を確認）
- ラベル：事実（調査結果）／論争（解釈）

## C-22
- 対象の主張：本教材全体。特に R3-28（Bartz v. Anthropic）など著作権訴訟、R3 の規制、R2 の企業比較の扱い。
- 反論・別の見方：本教材を作っているのは Anthropic 社の生成AI（Claude）であり、(1) Anthropic は R3-28 の訴訟の当事者、(2) R2 の性能・投資の比較で取り上げられる企業群の一員、(3) 「生成AIの理解」の論争（C-13）や「擬人化」の問題（C-14）について、自社製品が評価対象に含まれる。作り手が当事者である以上、意図しなくても、自社に有利な判決の部分を強調する、競合を厳しく書く、生成AIの能力を高く見積もる（あるいは過度に謙遜する）、といった偏りが入り得る。また、教材の筆者が生成AIであること自体が、C-20 の「AIを人文学の権威にする」問題の当事者でもある。
- 支持の程度：利益相反の開示は学術出版・報道の確立した規範。
- 出典：R3-28 の出典（判決資料）／C-20 の出典
- ラベル：規範

