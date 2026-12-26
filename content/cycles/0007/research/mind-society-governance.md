# R3 mind-society-governance 調査報告（P01-S07「学問体系と生成AIの位置」）

- 調査役：Researcher（R3）
- 調査日：2026-12-26〜27（日本時間）。WebFetch の取得日が「stored copy」と表示された資料は、表示された取得日時を補足に記した。
- 中心の問い：人間の知能とAIの知能は何が同じで何が違うのか。誰が作り、誰が規制し、誰が代価を払うのか。
- 主張数：40件（R3-01〜R3-40）。うち時事の再確認3件（R3-38〜40）。時事候補は末尾に別記。
- 凡例：【未確認】＝WebSearch/WebFetch で本文を確認できず、記憶または二次情報に頼った部分。

---

## A. 人間の脳とLLM（数の桁を比べる）

## 主張 R3-01
- 内容：成人男性の脳のニューロン数は平均約861億（86.1±8.1 billion）、非ニューロン細胞は約846億で、両者はほぼ同数。大脳皮質にあるのは全ニューロンの約19%にとどまる（小脳に多い）。測定法は等方性分画法（isotropic fractionator：脳を溶かして核を数える方法）。
- ラベル：事実
- 確信度：high
- 出典：Equal numbers of neuronal and nonneuronal cells make the human brain an isometrically scaled-up primate brain｜Azevedo FA, Carvalho LR, Grinberg LT, et al.｜J Comp Neurol（Wiley-Liss）｜2009｜https://pubmed.ncbi.nlm.nih.gov/19226510/
- 関連ノード：thm.mind、q.human-vs-ai-intelligence
- 補足：標本は少数の成人男性脳（例数はPubMed要旨に記載なし。本文では4例【未確認】）。「1000億」という古い通説を置き換えた数字。女性・個人差は別途。LLMの「パラメータ数」とニューロン数・シナプス数は同じ種類の量ではない（比べるならシナプス約100兆の方が近いとの見方もあるが、出典未確認のため教材で数値として使わないこと）。

## 主張 R3-02
- 内容：人間の脳全体の消費電力はおよそ20W。うち大脳皮質の灰白質は約3W、そのうち約9W分は熱として失われるとの推計がある。ノートPC（約80W）より少ない電力で動く。
- ラベル：事実（全体約20W）／理論（内訳の推計）
- 確信度：high（全体）／medium（内訳）
- 出典：Brain power｜Vijay Balasubramanian｜PNAS 118(32): e2107022118｜2021｜https://pmc.ncbi.nlm.nih.gov/articles/PMC8364152
- 関連ノード：thm.mind、con.encephalization、con.ai-energy-demand
- 補足：Levy & Calvert 2021 の ATP 収支の推計を紹介した論説。内訳はLennie 2003と異なり、推計方法に依存。既存 con.encephalization の「脳は体重の約2%で約20%のエネルギーを使う」と整合。

## 主張 R3-03
- 内容：子どもが耳にする言語量は、豊かな環境で月10⁶語程度が上限の目安で、5歳までに約6×10⁷語、20歳までに約2×10⁸語。言語の少ない環境ではその1/10程度。一方、LLMの学習量は GPT-3 で約5×10¹¹トークン、Chinchilla で約10¹²トークン。LLMは子どもより最大で約5桁（10万倍）多い言語に触れている。
- ラベル：事実（推計値として）
- 確信度：medium（いずれも推計。トークンと語は同じ単位ではない）
- 出典：Bridging the data gap between children and large language models｜Michael C. Frank｜Trends in Cognitive Sciences 27(11)｜2023｜https://sites.socsci.uci.edu/~lpearl/colareadinggroup/readings/Frank2023_ChildrenLLMs.pdf（著者論文の写し）
- 関連ノード：q.human-vs-ai-intelligence、con.llm
- 補足：子どもの値は録音コーパスからの外挿（Roy ら 2015、Bergelson ら 2019 等）。「人間はなぜ少ないデータで言語を学べるのか」は未解決で、生得的な制約、身体・社会的相互作用、多感覚入力などの説明が競合。

## 主張 R3-04
- 内容：Meta の Llama 3（2024年）の最大モデルは4050億パラメータで、15.6兆（1.56×10¹³）テキストトークンで事前学習された。Frank 2023 の示した GPT-3 の約30倍で、子どもとの差はさらに広がっている。
- ラベル：事実
- 確信度：high
- 出典：The Llama 3 Herd of Models｜Llama Team, AI @ Meta｜arXiv:2407.21783｜2024｜https://ar5iv.labs.arxiv.org/html/2407.21783 （要旨：https://arxiv.org/abs/2407.21783v3）
- 関連ノード：con.llm、q.why-genai-2020s
- 補足：最新の商用モデルの学習量は非公開が多い。数値は公開された一例として使う。

---

## B. 「理解」をめぐる論争

## 主張 R3-05
- 内容：チューリング（1950）は「機械は考えるか」を、文字だけの会話で人間と機械を見分けさせる「模倣ゲーム」に置き換えた。2000年ごろまでに「平均的な質問者が5分の会話で正しく見分ける確率が70%以下」になると予想した。SEPは、合格を思考の論理的な十分条件とはせず、取り消し可能な確率的証拠として扱う見方を紹介している（Block の「巨大な表引き機械」の反論など）。
- ラベル：論争（テストの意味）／事実（1950年の提案と予想の内容）
- 確信度：high
- 出典：The Turing Test｜Graham Oppy & David Dowe｜Stanford Encyclopedia of Philosophy｜2003初出、2021改訂｜https://plato.stanford.edu/entries/turing-test/
- 関連ノード：q.what-is-intelligence、thm.ai-history
- 補足：「30%」と書かれることがあるが、正確には「見分ける確率70%以下」＝「30%以上だまされる」。表記ゆれに注意。SEPの著者表示は取得結果では Dowe のみ表示（共著者 Oppy は【未確認】）。

## 主張 R3-06
- 内容：2025年の事前登録された三者間チューリング・テスト（5分会話）で、人間らしい人物設定を与えた GPT-4.5 は73%の確率で人間と判定され、本物の人間より多く「人間」と選ばれた。LLaMa-3.1-405B は56%、ELIZA 23%、GPT-4o（設定なし）21%。
- ラベル：事実（実験結果）
- 確信度：medium（査読前のプレプリント。人物設定の指示に大きく依存）
- 出典：Large Language Models Pass the Turing Test｜Cameron R. Jones, Benjamin K. Bergen｜arXiv:2503.23674｜2025｜https://arxiv.org/abs/2503.23674v1
- 関連ノード：q.human-vs-ai-intelligence、q.what-is-intelligence
- 補足：「チューリング・テストに通った＝理解している・知能がある」ではない（R3-05、R3-07）。むしろ「テストが測るのは会話上の人間らしさ」であることを示す例として使える。

## 主張 R3-07
- 内容：サール（1980）の「中国語の部屋」：中国語を知らない人が規則書どおりに記号を操作して正しい応答を返しても、中国語を理解してはいない。したがってプログラムの実行は理解を生まない――要約すれば「構文（記号操作）だけでは意味に足りない」。主な反論に、システム全体が理解しているとするシステム応答、身体とセンサーを与えるロボット応答、脳の神経発火を模擬する脳シミュレーター応答がある。
- ラベル：論争
- 確信度：high（議論の内容）／論争の決着はついていない
- 出典：The Chinese Room Argument｜David Cole｜Stanford Encyclopedia of Philosophy｜2004初出、2024-10-23改訂｜https://plato.stanford.edu/entries/chinese-room/
- 関連ノード：q.what-is-intelligence、thm.ethics
- 補足：SEPは「チューリング・テスト以来、認知科学で最も議論された哲学的論証」とし、批判的応答が多いことを記す（Dennett は誤謬と評価）。2024年改訂版にはLLMを扱う節（4.6）がある。支持の程度：哲学者の間でも賛否が分かれ、多数派の合意はない（SEPの評価部分は全文未読）。

## 主張 R3-08
- 内容：Bender・Gebru・McMillan-Major・Mitchell（筆名 Shmitchell）らの「確率的オウム」論文（FAccT 2021）は、言語モデルを「意味とのつながりなしに、学習データにある語の形を確率的につなぎ合わせる系」と表現し、巨大化に伴う環境コスト、学習データの偏り、意味の理解を誤って帰属する危険を論じた。
- ラベル：論争（理解の有無）／規範（リスクへの対処の提言）
- 確信度：high（論文の主張内容）
- 出典：Bender, E. M.（講演資料）"On the dangers of stochastic parrots"｜The Alan Turing Institute 講演スライド｜2021-07-08｜https://faculty.washington.edu/ebender/papers/Bender-Turing-Institute-July-2021.pdf ／ 論文本体：On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?｜Proceedings of FAccT 2021（DOI 10.1145/3442188.3445922 は取得ページで未表示＝【未確認】）
- 関連ノード：q.human-vs-ai-intelligence、q.what-is-intelligence、q.ai-society
- 補足：論文の主眼は「理解していない」という哲学的主張だけでなく、データ・環境・社会的害のリスク論。教材では二つを分けて書くこと。

## 主張 R3-09
- 内容：Othello（オセロ）の合法手の並びだけを学習した GPT 型モデルの内部に、盤面の状態を表す（非線形の）表現が自然に生じ、その表現を書き換えるとモデルの出力が変わった。テキストの統計だけから「世界モデル」が生じうる証拠として、確率的オウム論への反論に使われる。
- ラベル：理論（実証研究による支持）
- 確信度：medium（合成課題の小規模モデル。一般のLLMへの外挿は論争）
- 出典：Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task｜Kenneth Li, Aspen K. Hopkins, David Bau, Fernanda Viégas, Hanspeter Pfister, Martin Wattenberg｜arXiv:2210.13382（ICLR 2023 採択。採択の事実は取得ページで未表示＝【未確認】）｜2022/2023｜https://arxiv.org/abs/2210.13382
- 関連ノード：q.human-vs-ai-intelligence、q.math-of-learning
- 補足：後続研究で盤面表現は線形でも読み出せるとの報告あり【未確認】。R3-10の反対方向の証拠と並べて示すこと。

## 主張 R3-10
- 内容：生成モデルが暗黙に持つ「世界モデル」を、より厳しい指標（決定性有限オートマトンとして現実を定式化し、Myhill-Nerode の定理に基づく指標）で評価すると、ゲーム・論理パズル・道案内の課題で、既存の診断には合格するのに世界モデルの一貫性はずっと低く、少し違う関連課題で失敗しやすかった。
- ラベル：理論（実証研究）
- 確信度：medium
- 出典：Evaluating the World Model Implicit in a Generative Model｜Keyon Vafa, Justin Y. Chen, Ashesh Rambachan, Jon Kleinberg, Sendhil Mullainathan｜NeurIPS 2024（Advances in Neural Information Processing Systems 37）｜2024｜https://proceedings.neurips.cc/paper_files/paper/2024/hash/2f6a6317bada76b26a4f61bb70a7db59-Abstract.html
- 関連ノード：q.human-vs-ai-intelligence
- 補足：本文ではニューヨークの道路網の例が知られる（要旨では未確認）。「世界モデルがある／ない」の二択ではなく「どの程度、どれだけ頑健か」という程度問題であることを示す。

## 主張 R3-11（論争の整理）
- 内容：LLMが「理解」しているかについて、2026年末時点で研究者の合意はない。立場はおおむね (a) 記号操作・統計にすぎず理解はない（サール、Bender ら）、(b) 内部に世界の構造を部分的に表す表現が生じており、程度の差として理解を認めうる（Li ら）、(c) 「理解」の定義次第で答えが変わる概念の問題とする立場、に分かれる。実証的証拠は (b) の「部分的・脆い世界モデル」を支持する方向に積み上がりつつあるが（R3-09、R3-10）、それが人間の意味での理解かは哲学的に未決着。
- ラベル：論争
- 確信度：medium（整理は調査役の要約）
- 出典：R3-07〜R3-10 の各出典
- 関連ノード：q.what-is-intelligence、q.human-vs-ai-intelligence
- 補足：未確定だからといって全説が同等なわけではない。「完全に理解している」とする強い主張を支える証拠は乏しい。

## 主張 R3-12
- 内容：Butlin・Long ら19名（神経科学者・哲学者・AI研究者。Bengio を含む）の報告書（2023年8月）は、意識の科学理論（再帰処理理論、グローバル・ワークスペース理論、高次理論、予測処理、注意スキーマ理論など）から計算論的な「指標特性」を導き、既存AIを評価した。結論は「現在のAIシステムに意識のあるものはない」が、「意識あるAIを作ることに明白な障壁はない」。
- ラベル：論争（AIの意識）／理論（指標特性の方法）
- 確信度：high（報告書の内容）／AIの意識そのものは未知
- 出典：Consciousness in Artificial Intelligence: Insights from the Science of Consciousness｜Patrick Butlin, Robert Long, et al.（19名）｜arXiv:2308.08708｜2023｜https://arxiv.org/abs/2308.08708v1
- 関連ノード：q.what-is-intelligence、thm.ethics
- 補足：計算機能主義（正しい計算をすれば意識が生じうる）を作業仮説として採用しており、この前提を否定する立場（生物学的自然主義など）からは結論が変わる【前提の名称は報告書本文で確認、要旨には不記載】。

---

## C. 汎用技術と経済（予測は割れている）

## 主張 R3-13
- 内容：Eloundou らは、LLM を「汎用技術（GPT：General-Purpose Technology）」の性質をもつと論じ、職務のタスク単位でLLMへの「曝露（exposure）」を人間とGPT-4の両方で評価した。プレプリント版では、米国の労働者の約80%がタスクの少なくとも10%で、約19%がタスクの少なくとも50%で影響を受けうると推計。Science 掲載版（2024年6月）は、単純なインターフェースのLLM単体で職の半数超のタスクが影響を受けるのは約1.8%だが、補完的なソフトウェアの開発を含めると46%超に広がると要約されている。
- ラベル：理論（推計）
- 確信度：medium
- 出典：GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language Models｜Tyna Eloundou, Sam Manning, Pamela Mishkin, Daniel Rock｜arXiv:2303.10130v4｜2023｜https://arxiv.org/abs/2303.10130v4 ／ Science 版の紹介：GPTs are GPTs: Labor market impact potential of LLMs｜Centre for the Governance of AI｜2024-06-20｜https://www.governance.ai/research-paper/gpts-are-gpts-labor-market-impact-potential-of-llms（Science の巻号・DOIは【未確認】）
- 関連ノード：thm.ai-economy、q.ai-economy-effects、q.ai-vs-past-revolutions
- 補足：「曝露」は「代替される」ではなく「そのタスクを速くできる可能性」。数字は定義（どこまでの補完技術を含めるか）で大きく変わる。著者の一部はOpenAI所属で、利益相反の可能性も明記するとよい。

## 主張 R3-14
- 内容：顧客対応の担当者5,172人に生成AIの対話アシスタントを段階的に導入した研究で、1時間あたりの解決件数が平均15%上がった。効果は経験の浅い・技能の低い担当者で大きく（速さと質の両方）、最も熟練した担当者では速さの小さな改善と質のわずかな低下にとどまった。
- ラベル：事実（一企業の実証）
- 確信度：high（その企業・職種について）／他職種への一般化は medium
- 出典：Generative AI at Work｜Erik Brynjolfsson, Danielle Li, Lindsey Raymond｜The Quarterly Journal of Economics 140(2): 889–942｜2025｜https://econpapers.repec.org/RePEc:oup:qjecon:v:140:y:2025:i:2:p:889-942.
- 関連ノード：thm.ai-economy、con.ai-productivity-confounding
- 補足：NBER 版（2023）では「14%」とされ、QJE 掲載版の要旨は「15%」。教材では掲載版の15%を使うこと。段階導入を利用しているため、単純な相関よりも因果に近い推定（con.ai-productivity-confounding の対比例として有用）。

## 主張 R3-15
- 内容：アセモグル（2025, Economic Policy）は、影響を受けるタスクの割合とタスク単位のコスト削減から経済全体の効果を求める方法（Hulten の定理の応用）で、今後10年の米国の全要素生産性（TFP）の上昇を最大でも0.66%、学習の難しいタスクを考慮すると0.53%未満と推計した（年率ではなく10年の累計）。
- ラベル：理論（推計）／予測
- 確信度：medium
- 出典：The simple macroeconomics of AI｜Daron Acemoglu｜Economic Policy 40(121): 13–58｜2025｜https://econpapers.repec.org/RePEc:oup:ecpoli:v:40:y:2025:i:121:p:13-58.（NBER WP 32487、2024年版あり）
- 関連ノード：thm.ai-economy、q.ai-economy-effects
- 補足：楽観的な予測（年率1%超の生産性上昇など、民間金融機関の推計）とは1桁以上違う【楽観側の具体的数値は今回未確認】。日本の第Ⅱ期AI基本計画（R3-22）は、AI導入の加速でTFP上昇率が0.2ポイント上がるとの見込み（経済財政諮問会議資料）を引用しており、推計の幅を示す材料になる。

## 主張 R3-16
- 内容：デンマークで、AIチャットボットの導入調査と行政の労働記録を結び付けた差の差分析では、導入から2年後の賃金・労働時間への効果は「精度の高いゼロ」で、2%を超える効果は否定された。
- ラベル：事実（一国の実証）
- 確信度：medium（ワーキングペーパー、査読前）
- 出典：Large Language Models, Small Labor Market Effects｜Anders Humlum, Emilie Vestergaard｜BFI Working Paper（University of Chicago）｜2025-04-15｜https://bfi.uchicago.edu/working-paper/large-language-models-small-labor-market-effects/
- 関連ノード：thm.ai-economy、con.ai-productivity-confounding
- 補足：R3-14（個別作業で大きな効果）と R3-16（労働市場全体では小さい）は矛盾ではなく、「作業の効率化」が「賃金・雇用の変化」に結び付くまでの経路と時間差の問題として教えられる。

## 主張 R3-17
- 内容：ソロー（1987）の「コンピューターの時代はどこにでも見えるが、生産性の統計にだけは見えない」という言葉は「生産性の逆説」として知られる。説明として、コンピューターは経済全体では小さな割合にすぎない、測定の誤り（金融などの産出の測りにくさ、利便性が統計に乗らない）、電化と同様の普及の遅れ、期待ほど生産的でない、などが挙げられてきた。
- ラベル：事実（発言と議論の存在）／論争（原因）
- 確信度：high
- 出典：The Solow productivity paradox: What do computers do to productivity?｜Jack E. Triplett｜Brookings Institution｜1998/1999｜https://www.brookings.edu/articles/the-solow-productivity-paradox-what-do-computers-do-to-productivity/
- 関連ノード：q.ai-vs-past-revolutions、con.ai-productivity-confounding、thm.ai-economy
- 補足：原典は1987年7月12日の New York Times Book Review の書評【日付は未確認】。デイヴィッド（1990, src.david1990）は、電動機が工場の配置の作り直しを経て生産性に効くまで数十年かかったことから、情報技術にも同様の遅れがありうると論じた（既存資料。今回は本文を再確認していない）。

---

## D. 規制と統治（2026年12月時点）

## 主張 R3-18
- 内容：EU AI法（Regulation (EU) 2024/1689）は2024年8月1日に発効。適用は段階的で、総則と禁止される実践（第1・2章）は2025年2月2日から、汎用AI（GPAI）モデルの規定や罰則などは2025年8月2日から、全体の一般的な適用は2026年8月2日から。
- ラベル：事実
- 確信度：high
- 出典：Timeline – Artificial intelligence act｜Council of the European Union｜2026（2026-12-20取得）｜https://www.consilium.europa.eu/en/policies/artificial-intelligence-act/timeline-artificial-intelligence/ ／ Article 113（2026/1744 による改正後の条文）｜euaiact.com｜https://euaiact.com/article/113
- 関連ノード：thm.ai-governance、q.ai-control
- 補足：2025年2月2日と8月2日の日付は、理事会ページでなく第113条の条文（非公式サイトの統合版）で確認。原文はEUR-Lexで照合推奨。リスクに応じて義務を変える「リスクベース」の設計。

## 主張 R3-19
- 内容：EUは「デジタル・オムニバス（AI）」として AI法を改正した（Regulation (EU) 2026/1744、2026年7月8日採択、2026年7月27日発効）。高リスクAIの義務の適用を、附属書III（単体の高リスク用途）は2027年12月2日、附属書I（製品に組み込まれるもの）は2028年8月2日に延期した。経緯は、2025年11月の欧州委員会提案→2026年3月13日理事会の立場→5月7日暫定合意→6月29日理事会の最終承認。
- ラベル：事実
- 確信度：high
- 出典：Regulation (EU) 2026/1744 (Digital Omnibus on AI)｜European Parliament and Council｜Official Journal of the EU｜2026｜https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng （本文PDF：https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng/pdf 前文40、第1条(40)）／ 理事会タイムライン（上記）
- 関連ノード：thm.ai-governance、q.ai-control
- 補足：「規制を作った後に、産業競争力の懸念から適用を遅らせる」例。規制の後退か、実施の準備不足への現実的対応かは評価が分かれる（規範的判断）。

## 主張 R3-20
- 内容：同じ改正で、AI法の禁止事項に2点が追加され、2026年12月2日から適用された：(1) 特定できる人物の現実的な性的・裸の画像を本人の明示的同意なく生成・加工するAIシステム、(2) 児童性的虐待コンテンツを生成・加工するAIシステム。また、2026年8月2日以前に市場に出ていた合成コンテンツ生成システムの提供者は、第50条2項（AI生成物であることの機械可読な表示）に2026年12月2日までに対応する経過措置が置かれた。AIリテラシー（第4条）は「確保する義務」から「支援する措置」に緩められた。
- ラベル：事実
- 確信度：high
- 出典：Regulation (EU) 2026/1744｜EUR-Lex 本文PDF（第1条(5)(7)(39)(40)）｜2026｜https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng/pdf
- 関連ノード：thm.ai-governance
- 補足：時事候補①。いわゆる「ヌーディファイ（脱衣）アプリ」問題への対応。

## 主張 R3-21
- 内容：日本の「人工知能関連技術の研究開発及び活用の推進に関する法律」（令和7年法律第53号、いわゆるAI推進法）は2025年6月4日に公布・一部施行され、AI基本計画（第3章）とAI戦略本部（第4章）を含めて2025年9月1日に全面施行された。AI戦略本部の初会合は9月12日。条文に罰則規定はなく、国が不正利用事案を調査・分析し、事業者に指導・助言・情報提供を行う枠組み（第16条）。
- ラベル：事実
- 確信度：high
- 出典：AI法 全面施行 －次なるフェーズへ－｜内閣府｜2025-10-03｜https://www.cao.go.jp/press/new_wave/20251003.html ／ 法令本文（令和七年法律第五十三号）｜elaws.jp（e-Gov法令データの表示サイト）｜https://elaws.jp/view/507AC0000000053
- 関連ノード：thm.ai-governance、q.ai-control
- 補足：成立日（国会での可決）は2025年5月28日【未確認】。EUの「リスクベースの規制法」に対し、日本は「推進法＋既存法とガイドライン」という対照的な設計。

## 主張 R3-22
- 内容：日本初の「人工知能基本計画」は2025年12月23日に閣議決定され、2026年7月14日に第Ⅱ期計画（副題「日本ＡＸ、より強く、より豊かに」）が閣議決定された。「世界で最もAIを開発・活用しやすい国」を掲げ、計画は当面毎年変更するとしている。また、AI戦略本部は2025年12月19日に「人工知能関連技術の研究開発及び活用の適正性確保に関する指針」を決定した。
- ラベル：事実
- 確信度：high
- 出典：人工知能基本計画 ～日本ＡＸ、より強く、より豊かに～（令和8年7月14日閣議決定）｜内閣府｜2026｜https://www8.cao.go.jp/cstp/ai/ai_plan/aiplan_20260714.pdf ／ 人工知能基本計画（令和7年12月23日閣議決定）｜内閣府｜https://www8.cao.go.jp/cstp/ai/ai_plan/aiplan_20251223.pdf（表題のみ検索結果で確認）／ 適正性確保に関する指針｜内閣府｜https://www8.cao.go.jp/cstp/ai/ai_guideline/ai_guideline.html
- 関連ノード：thm.ai-governance
- 補足：第Ⅱ期計画は、2040年度までの官民投資想定（半導体68.0兆円など）とTFP上昇率+0.2ptの見込みを注で引用（R3-15と対比）。

## 主張 R3-23
- 内容：米国では2025年1月23日の大統領令14179「AIにおける米国の主導の障壁の除去」が前政権の方針を取り消し、2025年12月11日の大統領令14365「AIの国家政策枠組みの確保」が、州のAI法に対抗する方針を示した。内容は、司法長官によるAI訴訟タスクフォースの設置（30日以内）、商務長官による「負担の大きい」州法の評価（90日以内）、ブロードバンド補助金（BEAD）の一部を条件にすること、FCC・FTCの措置、州法に優先する連邦法の立案（子どもの安全などは除外）。
- ラベル：事実
- 確信度：high
- 出典：Executive Order 14365—Ensuring a National Policy Framework for Artificial Intelligence｜Executive Office of the President｜Federal Register Vol. 90, No. 239, pp. 58499–58501（2025-12-16）｜https://www.federalregister.gov/documents/full_text/text/2025/12/16/2025-23092.txt
- 関連ノード：thm.ai-governance、q.ai-control
- 補足：連邦と州の権限争い（連邦制）の問題。EO自体は州法を無効にできず、連邦法か裁判所の判断が必要。

## 主張 R3-24
- 内容：2026年10月時点で、州のAI法を連邦が無効化する（専占：preemption）法律は成立していない。2025年7月1日、上院は州AI法の10年凍結条項を99対1で予算法案から削除した。EO 14365が90日以内に求めた商務省の州法評価は、2026年10月中旬時点で未公表と報告されている。連邦の動きとしては、2026年4月に司法省がコロラド州AI法をめぐるxAIの訴訟に参加し、4月27日に執行停止の合意が成立した例がある。
- ラベル：事実
- 確信度：medium（大学の追跡調査に依拠。2026年11〜12月の変化は未確認）
- 出典：United States AI Policy 50-State Tracker｜Center for Assurance Research and Engineering（George Mason University）｜2026-10-21更新｜https://care.gmu.edu/state-ai-policy-a-50-state-tracker/
- 関連ノード：thm.ai-governance、q.ai-control
- 補足：検証役は2026年11〜12月の商務省・司法省の発表を一次情報で再確認すること。

## 主張 R3-25
- 内容：中国の「生成式人工智能服務管理暫行弁法」は国家インターネット情報弁公室など7部門が2023年7月10日に公布し、2023年8月15日に施行。社会主義核心価値観の堅持、合法な出所の学習データ、生成物への表示、世論に影響しうるサービスの安全評価とアルゴリズム届出などを求める。
- ラベル：事実
- 確信度：high
- 出典：生成式人工智能服务管理暂行办法｜国家互联网信息办公室ほか7部門｜2023｜https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm
- 関連ノード：thm.ai-governance、q.ai-control
- 補足：EU（権利・リスク）、米国（産業主導・連邦と州の争い）、中国（国家による内容管理と産業育成の両立）、日本（推進法）という四つの型を比べる教材の材料。

## 主張 R3-26
- 内容：広島AIプロセスは2023年5月のG7広島サミットで創設が指示され、2023年10月30日のG7首脳声明で高度なAIシステムの開発者向けの国際指針と国際行動規範が公表され、2023年12月に「広島AIプロセス包括的政策枠組み」が取りまとめられた。
- ラベル：事実
- 確信度：high
- 出典：令和6年版 情報通信白書「広島AIプロセス」｜総務省｜2024｜https://www.soumu.go.jp/johotsusintokei/whitepaper/ja/r06/html/nd142110.html
- 関連ノード：thm.ai-governance
- 補足：法的拘束力のない自主的な規範（白書の当該ページには拘束力の記述なし。非拘束である点は【未確認】だが、行動規範という性格からの一般的理解）。

## 主張 R3-27
- 内容：国連総会は2025年8月26日、決議 A/RES/79/325 をコンセンサスで採択し、「AIに関する独立国際科学パネル」と「AIガバナンスに関するグローバル対話」を設けた。パネルの40人の委員は2026年2月に総会が任命し、3月3日の初会合で共同議長を選出。パネルは軍事以外の分野のAIの機会・リスク・影響について年次報告を作り、グローバル対話で報告する。第1回グローバル対話は2026年7月6〜7日にジュネーブで開かれた。
- ラベル：事実
- 確信度：medium〜high（国連公式FAQ。共同議長の氏名は取得結果では Yoshua Bengio と Maria Ressa と表示されたが、検証役が再確認すること）
- 出典：Independent International Scientific Panel on AI – FAQ｜United Nations｜2026｜https://www.un.org/independent-international-scientific-panel-ai/en/faq
- 関連ノード：thm.ai-governance、q.ai-control
- 補足：IPCC（気候変動に関する政府間パネル）に似た「科学的評価」と「政策対話」を分ける設計。規則を作る権限はない。第1回対話の共同議長要約（un.org PDF）は取得に失敗。

---

## E. 著作権とデータ

## 主張 R3-28
- 内容：米国の Bartz v. Anthropic で、Alsup 判事は2025年6月、合法に購入した書籍でAIを学習させることはフェアユースになりうるが、海賊版から恒久的な中央ライブラリを作ることはフェアユースではないと判断した。その後の集団訴訟の和解（15億ドル、約40万冊超、1冊約3,000ドル）は2026年7月に連邦地裁（Martínez-Olguín 判事）が最終承認した。著作権の和解として過去最大とされる。
- ラベル：事実
- 確信度：high（判断と和解の存在）／medium（最終承認の日付：2026年7月20日と報じられる）
- 出典：Judge approves record $1.5 billion settlement involving Anthropic｜JURIST｜2026-07｜https://www.jurist.org/news/2026/07/judge-approves-record-1-5-billion-settlement-involving-anthropic/
- 関連ノード：thm.ai-governance、q.ai-control、q.creativity-authenticity
- 補足：報道（信頼できる法律ニュース）に依拠。和解は判例にならない。本教材の制作に使うAIの提供企業に関わる事件であり、利害関係を明記して中立に書くこと。

## 主張 R3-29
- 内容：米国第3巡回区控訴裁判所は2026年9月（9月29日付、公表30日）、Thomson Reuters v. Ross Intelligence で、Westlaw の判例要旨（ヘッドノート）を法律調査AIの学習に使ったことはフェアユースではないとする地裁判断を支持した。裁判所は、Ross のAIは独自の表現を「生成できない」点で、生成AIの学習を扱った Bartz 等の判断と区別した。
- ラベル：事実
- 確信度：high
- 出典：Thomson Reuters Enterprise Centre GmbH v. Ross Intelligence Inc., No. 25-2153（3d Cir. 2026）判決文｜Courthouse News 掲載のPDF｜https://www.courthousenews.com/wp-content/uploads/2026/09/opinion-thomson-reuters-v-ross-intelligence-ai-third-circuit-affirm-partial-summary-judgment.pdf
- 関連ノード：thm.ai-governance、q.ai-control
- 補足：「AI学習はフェアユースか」は米国でも事案ごとに結論が分かれ、生成AIか否か・入手方法・市場への影響が鍵。連邦控訴裁レベルで初の本格判断。

## 主張 R3-30
- 内容：英国の Getty Images v. Stability AI では、高等法院（2025年11月4日、[2025] EWHC 2863 (Ch)）で、学習が英国内で行われた証拠がないため学習に関する請求は取り下げられた。控訴院（2026年12月10日、[2026] EWCA Civ 1599、Arnold 判事ら3名）は Getty の控訴を全員一致で棄却した。「侵害複製物」であるには作品の全部または実質的部分の複製を含む必要があり、モデルの重みはそれに当たらない（原審を維持）、また英国著作権法の「物品（article）」は有体物に限られる、と判断した。
- ラベル：事実
- 確信度：high（判決の存在・日付）／medium（判断の要点は判決文の一部と法律事務所の解説による）
- 出典：Getty Images v Stability AI [2026] EWCA Civ 1599｜Court of Appeal (England and Wales)｜The National Archives Find Case Law｜2026-12-10｜https://caselaw.nationalarchives.gov.uk/ewca/civ/2026/1599?court=ewca%2Fciv ／ 原審判決 [2025] EWHC 2863 (Ch)｜Judiciary UK｜https://www.judiciary.uk/wp-content/uploads/2025/11/Getty-Images-v-Stability-AI.pdf ／ 解説：Getty Images v Stability AI: Court of Appeal dismisses Getty's appeal｜Burges Salmon｜2026-12｜https://www.burges-salmon.com/articles/102ofa3/getty-images-v-stability-ai-court-of-appeal-dismisses-gettys-appeal
- 関連ノード：thm.ai-governance、q.creativity-authenticity
- 補足：時事候補③。「どこで学習したか」が法的に決定的になる「領域の隙間」の問題。商標の判断は今回未確認。

## 主張 R3-31
- 内容：New York Times ほか対 OpenAI・Microsoft の訴訟（米国、統合事件 In re OpenAI）は、2026年12月時点でフェアユースについての判断は出ておらず、略式判決の申立てが係属中と報じられている。第3巡回区の Ross 判決は、同事件で米司法省が示した懸念に言及している。
- ラベル：事実（係属中であること）
- 確信度：low（報道・法律情報サイトのみ。裁判所の一次資料未確認）
- 出典：AI Copyright Lawsuits 2027｜Lawyer Monthly｜2026-12｜https://lawyer-monthly.com/2026/12/ai-copyright-lawsuits-2027 ／ R3-29 の判決文
- 関連ノード：thm.ai-governance
- 補足：教材では「係属中」とだけ書き、見通しを断定しない。

## 主張 R3-32
- 内容：日本の著作権法30条の4は、思想・感情の「享受」を目的としない利用（情報解析など）を原則として許諾なしに認める。文化庁の文化審議会著作権分科会法制度小委員会「AIと著作権に関する考え方について」（2024年3月15日）は、AI学習は原則として非享受目的に当たるが、(1) 学習データの創作的表現を出力させる目的の追加学習など享受目的が併存する場合、(2) 有料データベースの回避など著作権者の利益を不当に害する場合は例外になりうる、作風の模倣自体は侵害ではない、と整理した。法的拘束力はない。
- ラベル：事実（条文と文書の内容）／論争（解釈の境界）
- 確信度：high
- 出典：AIと著作権に関する考え方について｜文化審議会著作権分科会法制度小委員会（文化庁）｜2024-03-15｜https://www.bunka.go.jp/seisaku/bunkashingikai/chosakuken/hoseido/r05_07/pdf/94021801_03.pdf
- 関連ノード：thm.ai-governance、q.creativity-authenticity
- 補足：日本は学習に寛容な法制度の代表例とされるが、「享受目的」の境界は今後の裁判で決まる。

---

## F. 見えにくい労働と代価

## 主張 R3-33
- 内容：TIME誌（2023年1月18日）は、OpenAI が委託した Sama 社のケニアの作業者が、暴力・ヘイト・性的虐待を描く文章に有害性のラベルを付け、ChatGPT の有害表現検出器の学習データを作っていたと報じた。手取りは時給約1.32〜2ドル（OpenAIがSamaに払った契約単価は時給12.50ドル）、面談した4人全員が精神的な傷を訴えた。Sama は時給1.46〜3.74ドル（税引後）で個別カウンセリングもあったと反論。
- ラベル：事実（報道された内容）
- 確信度：low（単独の報道。双方の主張が食い違う）
- 出典：Exclusive: OpenAI Used Kenyan Workers on Less Than $2 Per Hour to Make ChatGPT Less Toxic｜Billy Perrigo｜TIME｜2023-01-18｜https://time.com/6247678/openai-chatgpt-kenya-workers/
- 関連ノード：q.ai-society、新規候補（下記 con.ai-data-labor）
- 補足：「AIは自動で賢くなる」のではなく、人間の判断（ラベル付け・評価）に支えられていることを示す例。個人の名前は教材に載せない。

## 主張 R3-34
- 内容：ケニアの控訴院は2024年9月20日、Meta の下請け Sama に雇われたコンテンツ・モデレーター180人超の大量解雇などをめぐり、Meta をケニアで訴えることができるとする労働裁判所の判断を支持した。原告は、組合結成の試みの後の不当解雇、精神的支援の欠如、月約6万ケニア・シリング（約414ドル）の賃金などを訴え、16億ドルの補償を求めている。
- ラベル：事実
- 確信度：medium（地元テック報道。判決文未確認）
- 出典：Meta Loses Appeal in Kenya, Set to Face Lawsuit Over Mass Moderator Firings｜tech-ish｜2024-09-20｜https://tech-ish.com/2024/09/20/meta-facebook-sama-court-of-appeal/
- 関連ノード：q.ai-society、新規候補 con.ai-data-labor
- 補足：生成AIではなくSNSのモデレーションの事例だが、同じ「見えない労働」の構造。本案の判決は未確認。

## 主張 R3-35
- 内容：ILO の「世界の雇用と社会の見通し2021」は、デジタル労働プラットフォームが過去10年で5倍に増えたこと、オンラインのプラットフォーム労働者の半数は時給2ドル未満であること、南の国々で外注のオンライン作業を行う労働者は先進国の同業者より稼ぎが少ないことを報告した（約12,000人の労働者と85企業の代表への調査・面接）。
- ラベル：事実
- 確信度：high（公的機関の報告）
- 出典：Digital platform workers need more protection（WESO 2021 の発表）｜International Labour Organization｜2021-02-23｜https://www.ilo.org/global/about-the-ilo/newsroom/news/WCMS_771909/lang--en/index.htm
- 関連ノード：q.ai-society、thm.ai-economy、新規候補 con.ai-data-labor
- 補足：AIのデータ作業に限定した統計ではない（マイクロタスク全般）。2021年時点。

---

## G. 半導体の輸出規制

## 主張 R3-36
- 内容：米国は2022年10月、先端の論理チップと製造装置の対中輸出を規制し（Nvidia は性能を落とした A800・H800 で対応）、2023年10月に性能基準を厳格化（Nvidia は H20 で対応）、2024年12月に製造装置と高帯域メモリ（HBM）へ拡大、2025年1月に世界全体を三層に分ける「AI拡散規則」を出した。トランプ政権は2025年5月にAI拡散規則の撤回を表明、2025年4月にH20を許可制にした後、8月には売上の15%を政府に納める条件でH20等の対中販売を認め、12月8日には売上の25%を条件にH200の販売を認めると表明した。2026年1月、商務省産業安全保障局（BIS）は対中許可の審査方針を「原則不許可」から「個別審査」に改めた。一方で中国側が輸入を認めず、H200の対中出荷は2026年11月時点でも滞っていると報じられる。
- ラベル：事実
- 確信度：high（2022〜2026年1月の規則の変遷）／medium（中国側の対応は報道ベース）
- 出典：U.S. Export Controls and China: Advanced Semiconductors（R48642）｜Congressional Research Service｜2026-12-11更新｜https://www.everycrsreport.com/reports/R48642.html ／ Revision to License Review Policy for Advanced Computing Commodities｜BIS｜Federal Register 2026-01-15｜https://www.federalregister.gov/documents/2026/01/15/2026-00789/revision-to-license-review-policy-for-advanced-computing-commodities（表題のみ確認）
- 関連ノード：thm.ai-governance、con.semiconductor、q.ai-control
- 補足：安全保障（先端AIの軍事利用の抑止）と産業利益（米企業の売上）の間で政策が揺れていることを示す。日付の細部（2022年10月7日、2023年10月17日）はCRSページで未確認【未確認】。

## 主張 R3-37
- 内容：BIS は2026年11月19日、「先端半導体への遠隔アクセスへの対処」と題する暫定最終規則を官報掲載と同時に施行した。海外のデータセンターを通じて中国など懸念国（D:5国・マカオ）に本社を置く企業へ一定規模（合計TPP 1,200万超）の計算能力を提供するには許可が必要になり、インドネシア・マレーシア・シンガポール・タイ・ブラジルへの先端計算品の輸出も許可制にした。同時に、バイデン政権のAI拡散規則を正式に撤回した（モデル重みの規制も削除）。意見募集は2027年1月19日まで。
- ラベル：事実
- 確信度：high（BIS の FAQ と法律事務所の解説で一致）
- 出典：Remote Access Rule Frequently Asked Questions｜Bureau of Industry and Security, U.S. Department of Commerce｜2026-12-01更新｜https://www.bis.gov/media/documents/faq-12.1.2026.pdf ／ BIS Issues Interim Final Rule Restricting Remote Access to Advanced Semiconductors…｜Akin Gump｜2026-11｜https://www.akingump.com/en/insights/alerts/bis-issues-interim-final-rule-restricting-remote-access-to-advanced-semiconductors-adding-five-countries-to-advanced-computing-license-requirements-and-formally-rescinding-ai-diffusion-rule
- 関連ノード：thm.ai-governance、con.semiconductor
- 補足：時事候補②。「チップを売らない」から「クラウド経由の計算力も管理する」への拡大。チップの物理的な輸出だけでは計算能力を管理できないことを示す。

---

## H. 前回からの時事の再確認（2026年12月）

## 主張 R3-38（国連事務総長）
- 内容：グテーレス事務総長の任期は2026年12月31日に終わるが、安全保障理事会は7月以降11回の投票でも後任に合意できず、常任理事国5か国すべての支持を得た候補はいなかった。安保理は2026年12月21日に、国連事務次長（管理戦略・政策・コンプライアンス担当）のキャサリン・ポラード氏（ガイアナ出身）を「暫定（caretaker）事務総長」とする決議を採択し、総会は12月23日に任命した。任期は2027年1月1日〜2月28日の2か月で、同氏は正式な後任の候補とはされない。暫定の指導者の選出は1961年以来で、国連を率いる初の女性となる。正式な後任の選出は継続中。
- ラベル：事実
- 確信度：high
- 出典：UN General Assembly appoints Catherine Pollard as Caretaker Secretary-General｜UN News｜2026-12-23｜https://news.un.org/en/story/2026/12/1169065 ／ General Assembly, 54th Meeting (resumed) 23 December 2026（予定告知）｜UN Press｜https://press.un.org/en/blog/ga12821 ／ UN appoints Catherine Pollard as interim secretary-general｜Euronews｜2026-12-23｜https://www.euronews.com/2026/12/23/un-appoints-catherine-pollard-as-interim-secretary-general
- 関連ノード：既存の国連関連ノード（src.thenational2026-11-30-sg、src.ap2026-12-04-sg を更新）
- 補足：前回「グリンスパン氏が予備投票で先行」等と書いた記述は、正式任命に至っていないため「結果」として扱わないこと。11回目の予備投票の詳細・決議番号は未確認。

## 主張 R3-39（ナミビアとドイツの共同宣言）
- 内容：2026年12月15日時点で、ナミビアとドイツの共同宣言（1904〜08年のジェノサイドの承認と和解）は未署名。ナミビア政府によると、修正案は司法長官室の審査中で、その後国民議会に諮り、両国が「合意する日に」署名する。修正点は補償額、支払期間、「贈与（grant）」という語、最終的解決とするか否か、ディアスポラの除外など。補償事業を運営する特別目的事業体（SPV）を置く案。11月には伝統的指導者が12月までの妥結を求めていた。
- ラベル：事実
- 確信度：medium（ナミビア国営紙・新華社。政府の一次発表未確認）
- 出典：State vows fair genocide reparations for all｜Loide Jason｜New Era｜2026-12-15｜https://neweralive.na/state-vows-fair-genocide-reparations-for-all/ ／ Namibia, Germany urged to seal genocide reparations deal｜Xinhua｜2026-11-07｜https://english.news.cn/africa/20261107/c9a2681c7a8d457c99c600057354e752/c.html
- 関連ノード：既存（src.newera2026-namibia、src.allafrica2026-namibia 等を更新）
- 補足：ドイツ側の謝罪の形式は記事に記載なし。

## 主張 R3-40（フランスの補償法案と仏・ハイチ合同歴史家委員会）
- 内容：フランス国民議会は2026年12月3日、「奴隷貿易と奴隷制から生じた損害の賠償に関する法律案」を第一読会で可決した（賛成134・反対0・棄権49。RNは棄権）。内容は、(1) 2001年のトビラ法の人道に対する罪へのフランスの関与による損害と賠償の方法を検討する有識者委員会（18か月以内に報告）、(2) 1825年の「独立賠償金」1億5千万金フランについてフランスがハイチに負う額と返還の方法を検討する仏・ハイチの専門家委員会、(3) 1685〜1946年に奴隷を収容した不動産の一覧についての政府報告。元老院での審議前で、法律としては未成立。仏・ハイチ合同歴史家委員会（2025年4月17日にマクロン大統領が発表）の勧告は、12月3日の審議時点で「まだ知られていない」とされ、最終報告の提出は確認できなかった。
- ラベル：事実
- 確信度：high（法案の可決と内容）／medium（委員会報告が未提出であること：議員の発言と報道に依拠）
- 出典：Texte adopté n° 387（provisoire）｜Assemblée nationale｜2026-12-03｜https://www.assemblee-nationale.fr/dyn/17/textes/l17t0387_texte-adopte-provisoire.pdf ／ Réparations de l'esclavage : l'Assemblée vote, le RN s'abstient｜NosParlementaires｜2026-12｜https://nosparlementaires.fr/actualites/reparations-esclavage-assemblee-vote-rn-abstention-haiti ／ Tension et flou autour des travaux du CNHRR et de la Commission franco-haïtienne｜Le Nouvelliste｜2026-02-11｜https://lenouvelliste.com/article/264170/tension-et-flou-autour-des-travaux-du-cnhrr-et-de-la-commission-franco-haitienne
- 関連ノード：既存（src.rtvc2026-haiti-dette、src.an2026-haiti-commission を更新）
- 補足：「補償を決めた法律」ではなく「補償の条件を検討する委員会を作る法案」である点を誤解なく書くこと。

---

## 時事候補（教材第10節用：2026年10〜12月の規制・統治の出来事）

1. **2026-12-02 EU AI法の新たな禁止事項の適用開始**（同意のない性的ディープフェイク生成AI・児童性的虐待コンテンツ生成AIの禁止。既存の生成AIへのAI生成表示の経過措置もこの日まで）。一次資料：Regulation (EU) 2026/1744 第1条(7)(39)(40)｜https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng/pdf （R3-20）
2. **2026-11-19 米BIS「先端半導体への遠隔アクセス」暫定最終規則の施行とAI拡散規則の正式撤回**。一次資料：BIS Remote Access Rule FAQ（2026-12-01更新）｜https://www.bis.gov/media/documents/faq-12.1.2026.pdf （R3-37）
3. **2026-12-10 英国控訴院 Getty Images v Stability AI 判決**（モデルの重みは侵害複製物に当たらない）。一次資料：[2026] EWCA Civ 1599｜https://caselaw.nationalarchives.gov.uk/ewca/civ/2026/1599?court=ewca%2Fciv （R3-30）
- 参考（AI以外の統治）：2026-12-23 国連総会がポラード氏を暫定事務総長に任命（R3-38、UN News）。

---

## 担当範囲で見つけた、地図にない重要な概念（新規ノード候補）
- `con.turing-test`（チューリング・テスト／模倣ゲーム, level: concept, 親: q.what-is-intelligence）：R3-05, R3-06
- `con.chinese-room`（中国語の部屋, concept, 親: q.what-is-intelligence）：R3-07
- `con.stochastic-parrot-vs-world-model`（確率的オウム対世界モデルの論争, controversy/concept, 親: q.human-vs-ai-intelligence）：R3-08〜R3-11
- `con.ai-consciousness-indicators`（AIの意識と指標特性, concept, 親: q.what-is-intelligence）：R3-12
- `con.data-efficiency-gap`（子どもとLLMの学習データ量の差, concept, 親: q.human-vs-ai-intelligence）：R3-03, R3-04
- `con.general-purpose-technology`（汎用技術, concept, 親: thm.ai-economy / q.ai-vs-past-revolutions）：R3-13, R3-17
- `con.productivity-paradox`（生産性の逆説, concept, 親: q.ai-vs-past-revolutions）：R3-17（src.david1990 を接続）
- `con.ai-regulatory-models`（AI規制の四つの型：EU・米・中・日, concept, 親: thm.ai-governance）：R3-18〜R3-26
- `evt.eu-ai-act`（EU AI法の成立・施行と2026年改正, event, 親: thm.ai-governance）：R3-18〜R3-20
- `evt.japan-ai-promotion-act`（日本のAI推進法と基本計画, event, 親: thm.ai-governance）：R3-21, R3-22
- `con.ai-copyright-training`（AI学習と著作権：フェアユース・30条の4・領域性, concept, 親: thm.ai-governance）：R3-28〜R3-32
- `con.ai-data-labor`（データ作業・モデレーションの見えにくい労働, concept, 親: q.ai-society）：R3-33〜R3-35
- `con.chip-export-controls`（先端半導体と計算能力の輸出規制, concept, 親: thm.ai-governance, 関連: con.semiconductor）：R3-36, R3-37
- `con.un-ai-governance`（国連のAI科学パネルとグローバル対話, concept, 親: thm.ai-governance）：R3-27

## 既存ノードの誤りの疑い・更新が必要な点
1. **国連事務総長の選出関連（src.thenational2026-11-30-sg、src.ap2026-12-04-sg を使うノード）**：12月上旬時点の「未合意・グリンスパン氏先行」の記述は古い。2026年12月21日の安保理決議・23日の総会でポラード氏が2か月の暫定事務総長に任命され、正式な後任は未定（R3-38）。「次の事務総長は○○」と書いていれば誤り。
2. **ナミビア関連（src.allafrica2026-namibia「ほぼ最終段階」等）**：12月15日時点でも未署名。署名済みと読める記述があれば訂正（R3-39）。
3. **フランス・ハイチ関連（src.rtvc2026-haiti-dette）**：12月3日の可決は第一読会であり、法律の成立ではない。合同歴史家委員会の最終報告は提出が確認できない（R3-40）。
4. **con.llm**：「文章の続きを予測することを基本に」は事前学習としては正しいが、現在のLLMは人間のフィードバックによる強化学習（RLHF）などの事後学習と、人間によるデータ作業（R3-33）に大きく依存する。要約に一言加えることを提案（事後学習の出典は今回未取得【未確認】）。
5. **con.encephalization**：「脳は体重の約2%で酸素と血流の約20%を使う」は概ね妥当。絶対値として「約20W」（R3-02、PNAS 2021）を補えば、AIとの比較の橋渡しになる。誤りではない。
6. **thm.ai-governance**：要約が「国家競争・安全保障・制度設計」に限られ、著作権・データ労働・連邦と州の権限争いが入っていない。範囲の拡張を提案。
7. **Brynjolfsson らの数値**：既存の教材・ノードで「14%」と書いていれば、QJE 2025 掲載版では「15%」（R3-14）。

## 検証役への申し送り
- R3-27 の共同議長の氏名、R3-24 の2026年11〜12月の米国の動き、R3-21 の成立日、R3-31 の訴訟状況は一次資料での再確認を推奨。
- 本教材の制作に使われるAIの提供企業（Anthropic）が当事者の事件（R3-28）は、記述の中立性を別途確認すること。
