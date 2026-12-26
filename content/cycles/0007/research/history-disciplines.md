# R1 history-disciplines 調査報告（P01-S07「学問体系と生成AIの位置」）

- 調査役：Researcher（R1）
- 調査日：2026-12-27（WebSearch／WebFetch で確認。各出典の URL は実際に開いたもの）
- 担当の問い：AI研究は何度、何に期待し失望したのか／2017年までに、どの学問の何が合流したのか／学問はそれぞれ何を、どんな方法と証拠で知るのか
- 主張数：39件（R1-01〜R1-33、R1-34a〜d、R1-35〜R1-36）
- 注意：開けなかった URL（下記「確認できなかった資料」）は根拠にしていない。記憶だけに基づく補足には【未確認】を付けた。

### 確認できなかった資料（根拠に使っていない）
- https://home.dartmouth.edu/about/artificial-intelligence-ai-coined-dartmouth （既存資料 src.dartmouth-ai。今回は取得許可がタイムアウトして開けず。再確認が必要）
- https://link.springer.com/article/10.1007/BF02478259 （McCulloch & Pitts 1943 の出版社ページ。同上）
- https://arxiv.org/abs/1404.7828 （Schmidhuber 2015 総説。同上）
- https://www.acm.org/media-center/2019/march/turing-award-2018 、nobelprize.org の物理学賞 2024 プレスリリース／summary／popular information（いずれもサイト側エラー）。代わりに ACM Bulletin 版と nobelprize.org の受賞者 facts ページで確認した。
- https://ojs.aaai.org/ （AI Magazine。ボット遮断）

---

## A. 学問の地図：何を、どんな方法と証拠で知るか

## 主張 R1-01
- 内容：数学（形式科学）では、結論の正しさは主に「証明」によって確かめられる。主流の見方では、証明が厳密であるとは、原理的に形式的な論理の言葉に書き直せることを意味し、数学は経験に頼らない（ア・プリオリな）知識を与えるとされてきた。ただし実際の数学者は形式化された証明を逐一確かめるわけではなく、図や非形式的な論証も受け入れている。
- ラベル：理論（学問方法論の標準的見解と、それへの異論）
- 確信度：high
- 出典：The Philosophy of Mathematical Practice｜（SEP 項目）｜Stanford Encyclopedia of Philosophy｜Summer 2026 版｜https://plato.stanford.edu/archives/sum2026/entries/mathematical-practice/
- 関連ノード：con.disciplinary-evidence
- 補足：反対側の見方として、ラカトシュ（Lakatos 1976）は数学の発展を「準経験的」とみなし、反例によって定理や定義が修正されてきたと論じた。1977年のアペル＝ハーケンによる四色定理の計算機支援証明は、数学的知識のア・プリオリ性に疑問を投げかけたとされる（同項目）。2005年には四色定理の証明が、2017年にはケプラー予想の証明が対話型定理証明器で形式検証された（同項目）。→「形式科学＝絶対確実」という単純化は避ける。

## 主張 R1-02
- 内容：自然科学の方法は単一ではない。仮説から観測可能な帰結を導いて確かめる仮説演繹法、規則性を集める帰納、反証を重視するポパーの反証主義などがあり、科学哲学では20世紀末までに「唯一の科学的方法」を探す試みは下火になった。現在は、分野・時代・制度によって方法が異なることを認める「ほどほどの多元主義」が妥当とする見方が有力である。
- ラベル：理論
- 確信度：high
- 出典：Scientific Method｜（SEP 項目）｜Stanford Encyclopedia of Philosophy｜（現行版、2026-12 取得）｜https://plato.stanford.edu/ENTRiES/scientific-method/
- 関連ノード：con.disciplinary-evidence
- 補足：仮説演繹法では、予測が当たっても仮説は証明されず、ある程度の「確証」が得られるだけ（Hempel）。同項目は、方法が一つでないことは科学の信頼性の欠点ではなく理由だ、という見方を紹介している。教材では「自然科学＝実験」という単純化を避け、観測科学（天文学・地質学）も含めて書くこと。

## 主張 R1-03
- 内容：歴史学の知識は、過去を直接観察できないため、痕跡・文書・証言などの史料から推論する「間接的で推論的な」知識である。歴史の説明の仕方には論争がある。ヘンペルは、歴史の説明も自然科学と同じく一般法則によると主張した（被覆法則モデル）。これに対し、コリングウッドやディルタイの系譜は、行為者の意図や理由を理解すること（了解、Verstehen）が中心だと考えた。
- ラベル：論争
- 確信度：high
- 出典：Philosophy of History and Historiography｜（SEP 項目）｜Stanford Encyclopedia of Philosophy｜（現行版、2026-12 取得）｜https://plato.stanford.edu/ENTRIES/history/
- 関連ノード：con.disciplinary-evidence
- 補足：被覆法則モデルへの批判として、持ち出される法則は一般的すぎて情報がないか、特殊すぎて法則と呼べない、というものがある。ほかに、因果・反事実による説明（Carr、Woodward）や物語論的説明も紹介されている。互いに独立した複数の史料が一致すれば共通の起源の証拠になる、というベイズ的な説明（Tucker）もある。

## 主張 R1-04
- 内容：社会科学では、自然科学の方法（経験的検証・因果説明・価値中立）をそのまま採るべきだとする自然主義と、社会は人々にとっての意味でできているので理解（解釈）が目的だとする解釈主義が対立している。需要の法則のような「社会法則」には例外や時代・地域の限定がつきやすい。そのため、法則ではなく因果メカニズムを見つけるのが社会科学だという立場（エルスター）もある。
- ラベル：論争
- 確信度：medium（百科事典レベルの概説。SEP ではなく IEP）
- 出典：The Philosophy of Social Science｜（IEP 項目）｜Internet Encyclopedia of Philosophy｜（取得 2026-12）｜https://iep.utm.edu/t/soc-sci/
- 関連ノード：con.disciplinary-evidence
- 補足：エルスターによれば、メカニズムは「説明はできるが予測はできない」。社会科学者の使う分類そのものが人々の自己理解を作り変えるという、再帰性の問題も同項目で扱われている（フーコー）。方法論的個人主義と全体論の対立も同項目にある。AI（統計的学習）は「予測」に強く「説明」に弱いという対比を教材で示すとき、つなぎに使える。

---

## B. 計算と情報の基礎（〜1950年）

## 主張 R1-05
- 内容：エイダ・ラブレスは1842〜43年、メナブレアが書いたバベッジの解析機関に関するフランス語論文を英訳した。訳文は約25ページだったが、彼女は自分の注記A〜G（約41ページ）を加え、論文は原文の2倍以上の長さになった。注記Gにはベルヌーイ数をパンチカードで計算する反復手順が書かれている。ただし解析機関は完成せず、この手順が実行されたことはない。
- ラベル：事実
- 確信度：high
- 出典：An Enchantress of Number? Reassessing the Mathematical Reputation of Ada Lovelace｜Christopher Hollings, Ursula Martin, Adrian Rice｜Notices of the American Mathematical Society｜2024（3月号）｜https://www.ams.org/journals/notices/202403/noti2890/noti2890.html
- 関連ノード：evt.mechanical-calculation
- 補足：「世界初のプログラマー」という呼び方は論争的である。注記の代数部分はバベッジが下書きし、ラブレスがその誤りを見つけて差し戻したとされる。Misa（2016）は、注記をバベッジとの緊密な共同作業の産物とみる。ラブレスの能力を低く見る評価（Stein 1985 など）に対して、同論文の著者らは反論しているが、彼女を天才や単独の著者とは主張していない。

## 主張 R1-06
- 内容：ラブレスは注記Aで、解析機関には何かを独創する力はない、という趣旨を書いた（原文 "has no pretensions whatever to originate anything"）。チューリングは1950年の論文でこれを「ラブレス夫人の反論」として取り上げ、機械はしばしば人間を驚かせると応じた。この議論は、生成AIの「創造性」をめぐる議論の古い原型である。
- ラベル：論争
- 確信度：high
- 出典：①上記 Hollings, Martin, Rice 2024（AMS Notices）／② The Turing Test｜Graham Oppy, David Dowe｜Stanford Encyclopedia of Philosophy｜Fall 2020 版｜https://plato.stanford.edu/archives/fall2020/entries/turing-test/
- 関連ノード：evt.mechanical-calculation／q.creativity-authenticity
- 補足：SEP によれば、Bringsjord ら（2001）はチューリングの応答を不十分だとし、機械の独創性を測る「ラブレス・テスト」を提案した。

## 主張 R1-07
- 内容：チューリングは1936年（1936〜37年刊）の論文「計算可能数について──決定問題への応用」（Proceedings of the London Mathematical Society, ser. 2, 42: 230-265）で、のちに「チューリング機械」と呼ばれる計算のモデルを定義した。この論文はヒルベルトの決定問題（ある命題が証明可能かどうかを判定する一般的な方法はあるか）に否定的に答え、他の機械の動作表を読み取って模倣できる「万能機械」を示した。
- ラベル：事実
- 確信度：high
- 出典：Alan Turing｜Andrew Hodges｜Stanford Encyclopedia of Philosophy｜Summer 2006 版（アーカイブ）｜https://plato.stanford.edu/archives/sum2006/entries/turing/
- 関連ノード：evt.computation-theory／thm.computation
- 補足：同時期にチャーチ（ラムダ計算）も決定問題に否定的に答えたが、出典では確認していないので【未確認】。万能機械は「プログラムを内蔵した汎用計算機」という考え方の理論的な原型とされる。ただし、電子計算機の実際の設計にどれほど直接影響したかには諸説ある【未確認】。

## 主張 R1-08
- 内容：チューリングは1950年の論文「計算する機械と知能」（Mind 59: 433-460）で、「機械は考えるか」という問いを「模倣ゲーム」に置き換えた。審査員が文字のやりとりだけで人間と機械を見分ける、というゲームである。彼は、約50年後には記憶容量10^9程度の計算機が、平均的な質問者が5分間の質問で機械を正しく見抜く確率を70%以下にするだろうと予想した。
- ラベル：事実（論文の内容）／予測（チューリングの予想）
- 確信度：high
- 出典：①The Turing Test｜Oppy & Dowe｜SEP｜Fall 2020 版｜https://plato.stanford.edu/archives/fall2020/entries/turing-test/ ／②Alan Turing｜Hodges｜SEP｜Summer 2006 版｜https://plato.stanford.edu/archives/sum2006/entries/turing/
- 関連ノード：evt.computation-theory（新規候補 evt.turing-test を提案。下記）
- 補足：SEP によれば、多くの論者はこの予想を外れとみなしているが、「約50年」に幅があるとする見方もある。テストへの批判として、ブロックの「ブロックヘッド」（応答表だけで合格できる）や、テストが狭すぎる（Gunderson）・研究目標として有害（Hayes & Ford）などがある。SEP の Hodges 項目の版では Mind の巻を「50」と記しているが、一般には59巻（1950年）【未確認：出典間の不一致。原典で照合すること】。チューリングは同論文で「学習する機械」「子どもの機械」を教育する案も述べ、1948年の報告では訓練できる神経網状の「無組織機械」を提案していた（Hodges）。

## 主張 R1-09
- 内容：シャノンの「通信の数学的理論」（Bell System Technical Journal 27巻、1948年7月・10月）は、情報を確率で測る理論を立てた。この論文では、2を底とする情報の単位を「ビット」（binary digit の略。命名はテューキー）と呼んでいる。
- ラベル：事実
- 確信度：high
- 出典：A Mathematical Theory of Communication｜C. E. Shannon｜Bell System Technical Journal 27: 379–423, 623–656｜1948｜https://people.csail.mit.edu/dmoshkov/courses/codes/shannon1948.pdf （既存 src.shannon1948 と同じ文献）
- 関連ノード：evt.computation-theory／thm.computation
- 補足：情報理論は「意味」を扱わず、記号列の統計的性質を扱う。教材ではこの限定を明示すること。

## 主張 R1-10
- 内容：シャノン1948年論文の第3節は、英語を統計的に近似する系列を示している。文字が独立で等確率の場合（0次）、文字の出現頻度だけを使う場合（1次）、2文字・3文字の連なりの統計を使う場合と進み、さらに単語の頻度を使う場合（単語1次）、単語の連なりの確率を使う場合（単語2次）と、段階を追うごとに英語らしく見えることを示した。これは「直前の語から次の語を確率で選ぶ」という、今日の言語モデルにつながる発想（n-gram）の早い例である。
- ラベル：事実（論文の内容）／理論（言語モデルへの系譜づけ）
- 確信度：high（論文の内容）、medium（系譜づけ）
- 出典：同上 Shannon 1948（第3節 "The Series of Approximations to English"）
- 関連ノード：evt.computation-theory／新規候補 con.statistical-language-model
- 補足：シャノンの例文（単語2次 "THE HEAD AND IN FRONTAL ATTACK ON AN ENGLISH WRITER…"）は文法的にそれらしいが、意味は通らない。この「流暢さと意味の乖離」は、現代の言語モデルの議論にもそのまま通じる教材の素材になる。現代の LLM は n-gram ではなくニューラルネットで条件付き確率を推定する点が違う。

## 主張 R1-11
- 内容：マカロックとピッツは1943年、神経細胞を「発火する／しない」の二値の論理素子とみなし、その網が論理演算を表現できることを示した論文「神経活動に内在する観念の論理計算」を発表した（Bulletin of Mathematical Biophysics 5: 115–133）。
- ラベル：事実
- 確信度：medium（書誌は検索結果と PubMed の再録記録で確認したが、本文と出版社ページは開けなかった）
- 出典：A logical calculus of the ideas immanent in nervous activity. 1943（再録）｜W. S. McCulloch, W. Pitts｜PubMed 記録（Bull Math Biol 1990 再録）｜https://pubmed.ncbi.nlm.nih.gov/2185863/ ※検索結果で確認。ページ内容は未取得
- 関連ノード：evt.computation-theory／新規候補 evt.mcculloch-pitts
- 補足：巻・ページ（5: 115–133）は【未確認】。人工ニューロンの起点とされ、神経科学・論理学・計算理論の合流点として教材上重要。Verifier は原典での照合が必要。

## 主張 R1-12
- 内容：ウィーナーは1948年に『サイバネティクス──動物と機械における制御と通信』を著し、生物と電気機械に共通する制御・フィードバック・通信の理論を提唱した。名前はギリシャ語の「舵取り」に由来する。
- ラベル：事実
- 確信度：medium（大学図書館の解説。一次資料ではない）
- 出典：1948: Cybernetics, or, Control and Communication in the Animal and the Machine｜MIT Libraries（MIT150 "Infinite History" 150 books）｜MIT｜2011｜https://libraries.mit.edu/150books/2011/04/04/1948/
- 関連ノード：evt.computation-theory／新規候補 thy.cybernetics
- 補足：この MIT 図書館のページには「IBM の Deep Thought が1996年にカスパロフに勝った」とあるが、これは誤りの疑いがある。一般には、カスパロフに勝ったのは Deep Blue で、1996年の対局では1局だけ勝ち、1997年の再戦で勝ち越した【未確認】。教材には使わないこと。

---

## C. ダートマス（1955〜56年）と「AI」の語

## 主張 R1-13
- 内容：1955年8月31日付の「ダートマス夏季人工知能研究計画の提案書」は、マッカーシー（ダートマス大学）、ミンスキー（ハーバード大学）、ロチェスター（IBM）、シャノン（ベル研究所）の4人の名で書かれた。提案書は、学習をはじめ知能のあらゆる特徴は原理的に機械で模倣できるほど精密に記述できる、という「推測（conjecture）」を前提に掲げた。そのうえで、1956年夏にダートマス大学（ニューハンプシャー州ハノーヴァー）で10人による2か月の研究を行うことを提案した。
- ラベル：事実
- 確信度：high
- 出典：①A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence（提案書本文の大学授業用公開コピー）｜J. McCarthy, M. L. Minsky, N. Rochester, C. E. Shannon｜トリノ大学 e-learning 掲載｜1955（掲載年不明）｜https://elearning.unito.it/scienzeumanistiche/mod/resource/view.php?id=291914 ／②同提案書の所蔵記録｜Computer History Museum（カタログ番号 102720392）｜https://www.computerhistory.org/collections/catalog/102720392/ ／③AITopics 書誌（AI Magazine 2006年冬号に再録）｜https://aitopics.org/doc/journals:A828B051
- 関連ノード：evt.dartmouth
- 補足：提案書は7つの研究テーマを挙げていた。自動計算機、計算機に言語を使わせるプログラミング、ニューロン網、計算量の理論、自己改良、抽象化、ランダムさと創造性、である。「ニューロン網」がすでに入っていることから、記号AIとニューラルネットは最初から並存していたことが分かる。

## 主張 R1-14
- 内容：研究会は1956年6月18日から8月17日ごろまで開かれた。計画のとおりに全員が揃ったわけではなく、全8週間とどまったのはミンスキー、ソロモノフ、マッカーシーだけで、ほかの参加者は都合に合わせて出入りした。ロックフェラー財団の助成は申請額の半分だった。ニューウェルとサイモンは、この夏に記号論理とヒューリスティックを使う「ロジック・セオリスト」を発表した。
- ラベル：事実
- 確信度：medium（日付と滞在者は、ソロモノフのメモに基づく G. Solomonoff の記事。半額助成はマッカーシー本人の回想）
- 出典：①The Meeting of the Minds That Launched AI｜Grace Solomonoff｜IEEE Spectrum｜2023-05-06｜https://spectrum.ieee.org/dartmouth-ai-workshop ／②The Dartmouth Workshop—as planned and as it happened｜John McCarthy｜Stanford（講演スライド）｜2006頃｜https://www-formal.stanford.edu/jmc/slides/dartmouth/dartmouth/node1.html
- 関連ノード：evt.dartmouth
- 補足：「会議（conference）」というより、出入り自由の長期の研究会（workshop）だった。助成額（7,500ドルとよく言われる）は今回の出典では確認していない【未確認】。

## 主張 R1-15
- 内容：「人工知能（artificial intelligence）」という語は、1955年のダートマス提案書に由来する。マッカーシーは後年、この語を選んだ理由の一つとして、アナログなフィードバックを重視するサイバネティクスとの結びつきを避け、ウィーナーを指導者として仰ぐことも彼と論争することもしたくなかったことを挙げている。
- ラベル：事実（本人の回想）
- 確信度：medium（本人の未刊行の書評。回想であり、当時の記録ではない）
- 出典：①Review of "The Question of Artificial Intelligence"（B. Bloomfield 編）｜John McCarthy｜SAILDART（マッカーシーのファイル）｜1988-07｜https://www.saildart.org/REVIEW[W88,JMC]4 ／②McCarthy（2006頃）上記スライド｜https://www-formal.stanford.edu/jmc/slides/dartmouth/dartmouth/node1.html
- 関連ノード：evt.dartmouth／新規候補 thy.cybernetics
- 補足：AIとサイバネティクスは、人脈（シャノン、マカロックなど）でも研究テーマ（神経網・学習）でも重なっていた。語を分けたことは、学問の境界を引く「縄張り」の判断でもあった、と解釈できる（解釈。出典の明示はない）。

## 主張 R1-16（既存ノードの修正提案）
- 内容：既存の evt.dartmouth の要約「1956年、Artificial Intelligence の研究分野が形成された」は単純化しすぎである。確認できる事実は次のとおり。(a) 語は1955年の提案書で作られた。(b) 1956年の研究会は出入り自由の小規模なもので、計画どおりの共同研究にはならなかった。(c) ロジック・セオリストのような成果は会の前から進んでいた。(d) 提案書はニューロン網も研究テーマに含んでいた。分野の「形成」は、その後の研究室・学会・資金の制度化を含めた過程として書くべきである。
- ラベル：事実（a〜d）／理論（「形成は過程である」という位置づけ）
- 確信度：medium
- 出典：R1-13〜R1-15 の出典に同じ
- 関連ノード：evt.dartmouth（要約を「1955年の提案書で『人工知能』の語が生まれ、1956年夏の研究会がAI研究の象徴的な出発点とされる」程度に改めることを提案）
- 補足：「ダートマスでAIが誕生した」という語りは、のちに分野を正当化するための「創設神話」として機能した面がある、という指摘もある【未確認：出典は今回確認していない】。

---

## D. ニューラルネットの系譜

## 主張 R1-17
- 内容：ローゼンブラットは1958年、確率的な結合を持つ学習機械「パーセプトロン」を、脳における情報の貯蔵と組織化のモデルとして発表した（Psychological Review 65(6): 386–408）。
- ラベル：事実
- 確信度：high
- 出典：The perceptron: a probabilistic model for information storage and organization in the brain｜F. Rosenblatt｜Psychological Review 65(6): 386-408（PubMed 記録）｜1958｜https://pubmed.ncbi.nlm.nih.gov/13602029/
- 関連ノード：con.symbolic-and-statistical-ai／新規候補 evt.perceptron
- 補足：心理学の雑誌に載ったことが示すように、初期のニューラルネットは心理学・神経科学と工学の境界にあった。

## 主張 R1-18
- 内容：ミンスキーとパパートの『パーセプトロン』（1969）がニューラルネット研究を「終わらせた」という通説には異論がある。科学社会学者オラサランの研究（エディンバラ大学博士論文、1991）は次のように論じる。この本は単層パーセプトロンの限界を示したが、その結論、とくに多層網についての記述は解釈の余地が大きかった。論争が閉じたのは、本の論証そのものより、記号AIの台頭や資源・支持者の配分といった要因による。本の論点の多くは1960年代半ばにはすでに知られており、刊行前から危機は始まっていた。
- ラベル：論争
- 確信度：medium（一次的な社会学研究だが、一研究者の解釈）
- 出典：Historical Sociology of Neural Network Research｜Mikel Olazaran (Jose Miguel Olazaran Rodriguez)｜University of Edinburgh（博士論文）｜1991｜https://era.ed.ac.uk/bitstreams/dc0fad18-9a98-4b3a-acf1-9610af9592c6/download
- 関連ノード：con.symbolic-and-statistical-ai／thm.ai-history
- 補足：支持の程度は次のとおり。①「本が研究を止めた」とする通説は一般向けの解説に多い。②「本は閉鎖の原因ではなく、閉鎖の結果として決定版と読まれた」とするオラサラン説は科学史・社会学で有力。オラサランは、1970年代にニューラルネット研究は神経科学・心理学の側に移り、1980年代に誤差逆伝播法とともに論争が再開したとする。同著者の Social Studies of Science 論文（1996）もあるが、ページは開けなかった。

## 主張 R1-19
- 内容：甘利俊一は1967年の論文「適応的パターン分類器の理論」（IEEE Transactions、16(3): 299–307）で、確率的勾配法による学習の理論を示した。のちの共著論文（2018）は、この1967年の考えを、多層パーセプトロンの隠れ層（入力でも出力でもない層）の学習を可能にするためのものと位置づけている。
- ラベル：事実（書誌）／論争（「先行者」としての位置づけ）
- 確信度：medium
- 出典：①書誌｜S. Amari "A Theory of Adaptive Pattern Classifiers"｜researchr 書誌｜1967｜https://researchr.org/publication/Amari67/bibtex ／②Dynamics of Learning in MLP: Natural Gradient and Singularity Revisited｜Amari, Ozeki, Karakida, Yoshida, Okada｜Neural Computation 30: 1–33｜2018｜https://bsi-ni.brain.riken.jp/database/file/349/349.pdf ／③（位置づけの主張として）J. Schmidhuber, Connectionists メーリングリスト投稿｜2023-01-26｜https://mailman.srv.cs.cmu.edu/pipermail/connectionists/2023-January/039230.html
- 関連ノード：新規候補 evt.backpropagation
- 補足：②は甘利本人が共著者なので、自己評価を含む。③のシュミットフーバーは「1967〜68年に甘利が多層パーセプトロンを確率的勾配法で訓練した」と主張しているが、これは本人の個人的な歴史解説（メーリングリスト）であり、優先権論争の当事者的な立場からのものとして扱うこと。雑誌名は正確には IEEE Transactions on Electronic Computers EC-16 とされることが多い【未確認】。

## 主張 R1-20
- 内容：福島邦彦は1980年、位置がずれても同じ形を認識できる階層型ニューラルネット「ネオコグニトロン」を発表した（Biological Cybernetics 36: 193–202）。ヒューベルとウィーゼルの視覚野モデルにならい、単純型細胞に当たるS細胞と複雑型細胞に当たるC細胞の層を交互に重ねる構造で、教師なしの自己組織化で学習した。
- ラベル：事実
- 確信度：high
- 出典：Neocognitron: A Self-organizing Neural Network Model for a Mechanism of Pattern Recognition Unaffected by Shift in Position｜Kunihiko Fukushima｜Biological Cybernetics 36: 193–202｜1980｜https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf
- 関連ノード：evt.deep-learning（新規候補 evt.neocognitron または evt.cnn）
- 補足：現代の畳み込みニューラルネット（CNN）の構造上の先駆とされる。ただし学習法（誤差逆伝播法を使わない）は LeCun らの CNN と異なる。日本の研究者による基礎的な貢献として、教材で欧米中心の単線的な語りを避けるのに使える。

## 主張 R1-21
- 内容：ラメルハート、ヒントン、ウィリアムズは1986年、Nature（323: 533–536）に「誤差の逆伝播による表現の学習」を発表した。出力と目標の差を小さくするよう結合の重みを繰り返し調整することで、隠れ層が課題の有用な特徴を自ら表現するようになることを示し、多層ニューラルネットの学習法を広めた。
- ラベル：事実
- 確信度：high
- 出典：Learning representations by back-propagating errors｜D. E. Rumelhart, G. E. Hinton, R. J. Williams｜Nature 323: 533｜1986-10｜https://ui.adsabs.harvard.edu/abs/1986Natur.323..533R/abstract
- 関連ノード：新規候補 evt.backpropagation（親：thm.ai-history または con.symbolic-and-statistical-ai）
- 補足：要旨は、新しい特徴を作れない単純なパーセプトロン収束手続きとの違いを強調している。

## 主張 R1-22
- 内容：誤差逆伝播法の数学的な核（自動微分の「逆モード」）には先行研究がある。グリーワンクは、1970年に丸め誤差の推定を扱ったリンナインマーの修士論文を、今日の逆モードを提案したものとしている（ただし勾配の安価な計算法としては打ち出していなかった）。また、ウェアボスはニューラルネットの逆伝播を動機として、微分の前向き伝播と後ろ向き伝播を比較した。ウェアボスの1974年の博士論文『Beyond Regression』の存在は書誌で確認できる。
- ラベル：事実（先行研究の存在）／論争（誰を「発明者」とするか）
- 確信度：medium
- 出典：①Who Invented the Reverse Mode of Differentiation?｜Andreas Griewank｜Documenta Mathematica, Extra Volume: Optimization Stories, 389–400｜2012｜https://papers.baulab.info/papers/also/Griewank-2012.pdf （書誌ページ：https://www.maths.tcd.ie/EMIS/journals/DMJDMV/vol-ismp/52_griewank-andreas-b.html）／②Beyond Regression: New Tools for Prediction and Analysis in the Behavioral Sciences（書誌）｜Paul J. Werbos｜AITopics｜1974｜https://aitopics.org/doc/classics:80951EF5
- 関連ノード：新規候補 evt.backpropagation
- 補足：「1986年に誤差逆伝播法が発明された」とは書かないこと。「1986年の論文で広く知られ、使われるようになった。数学的な原理には1960〜70年代の先行研究がある」と書く。優先権の評価は論者によって分かれる。

## 主張 R1-23
- 内容：LeCun らは1989年、課題に合わせた制約（局所的な結合と重みの共有）をネットワークの構造に組み込み、誤差逆伝播法で学習させて、米国郵便公社の手書き郵便番号の数字を認識した（Neural Computation 1(4): 541–551）。
- ラベル：事実
- 確信度：high
- 出典：Backpropagation Applied to Handwritten Zip Code Recognition｜Y. LeCun, B. Boser, J. S. Denker, D. Henderson, R. E. Howard, W. Hubbard, L. D. Jackel｜Neural Computation 1: 541–551｜1989｜https://mlanthology.org/neco/1989/lecun1989neco-backpropagation
- 関連ノード：evt.deep-learning（新規候補 evt.cnn）
- 補足：書誌ページでは「局所結合・重み共有」の語は確認していない（要旨は「課題固有の制約を構造に組み込む」）。誤認識率は未確認。

## 主張 R1-24
- 内容：ホップフィールドは1982年、多数の単純な素子の集団的なふるまいから、一部の情報から記憶全体を思い出す「内容で検索できる記憶」が生まれることを示すモデルを発表した（PNAS 79(8): 2554–2558）。
- ラベル：事実
- 確信度：high
- 出典：Neural networks and physical systems with emergent collective computational abilities｜J. J. Hopfield｜PNAS 79(8): 2554-8｜1982-04｜https://pubmed.ncbi.nlm.nih.gov/6953413/
- 関連ノード：新規候補 evt.hopfield-network（R1-34 と関連）
- 補足：物理学（多体系・スピン系）の考え方がニューラルネットに入った例であり、「学問の合流」の具体例として使える。

---

## E. 期待と失望：「AIの冬」

## 主張 R1-25
- 内容：英国の科学研究評議会（SRC）の依頼で、応用数学者ライトヒルは1973年にAI研究の概観報告を書いた。報告はAIを三つに分けた。A：高度な自動化、B：AとCをつなぐロボット研究、C：計算機を使った中枢神経系の研究、である。そして「組合せ爆発」（扱う知識が増えると組合せが爆発的に増える問題）を一般的な障害とし、とくにBの成果を「まったく期待はずれ」と評した。報告は、分野としての一体性を疑い、AとCはそれぞれの応用分野や心理学・神経生物学に吸収されると見通した。
- ラベル：事実
- 確信度：high
- 出典：Artificial Intelligence: A General Survey（Part I）｜Sir James Lighthill｜Science Research Council（エディンバラ大学 AIAI の公開版）｜1973｜https://www.aiai.ed.ac.uk/events/lighthill1973/lighthill.pdf
- 関連ノード：thm.ai-history（新規候補 evt.ai-winters）
- 補足：報告は、当時最良のチェスプログラムを「経験を積んだアマチュア程度」と評し、ウィノグラードの自然言語研究を例外として評価した。

## 主張 R1-26
- 内容：ライトヒル報告が英国の「最初のAIの冬」を引き起こしたという標準的な語りについて、科学史家アガーは次のように論じる。報告が英国のAI研究を停滞させたことは認めつつ、それはAIへの狙い撃ちというより、実用的な問題解決と結びついた科学を最良とするライトヒルの一貫した信条によるものだった。報告後、SRC は A と C を別々に支援し、B（橋渡しのロボット研究）を支援しなくなった。打撃はエディンバラのミッチーのグループに集中した。1982年のアルヴィー計画で英国の支援は復活した。
- ラベル：論争
- 確信度：medium（査読誌掲載版の書誌は今回確認できず、UCL リポジトリの改訂稿で確認）
- 出典：What is science for? The Lighthill report on artificial intelligence reinterpreted（改訂稿）｜Jon Agar｜UCL Discovery（British Journal for the History of Science 向け改訂稿）｜2020頃｜https://discovery.ucl.ac.uk/10105726/3/Agar_What%20is%20science%20for,%20the%20Lighthill%20report%20and%20the%20purpose%20of%20artificial%20intelligence%20research,%20revised%20for%20BJHS.pdf
- 関連ノード：thm.ai-history（新規候補 evt.ai-winters）
- 補足：タイトルと掲載誌（BJHS 2020）は【未確認】。「冬」は資金・分野・国によって時期も深さも異なる、と教材に書く根拠になる。

## 主張 R1-27
- 内容：1980年代はエキスパートシステム（専門家の知識を「もし〜なら〜」の規則として書き込む方式）が期待を集めた。代表例のR1（のちのXCON）は、カーネギー・メロン大学のマクダーモットがDEC社のVAX-11/780の受注構成を自動化するために作った規則ベースのシステムで、1980年6月時点で772の規則を持ち、1980年1月以降500件超の注文を構成していた。ニルソンによれば、1989年までにDECの構成システム群は約17,500の規則に膨らみ、純利益は年4,000万ドル超と見積もられた。
- ラベル：事実
- 確信度：high（1980年の数値は原論文）、medium（1989年の数値はニルソンによる二次的な引用）
- 出典：①R1: an Expert in the Computer Systems Domain｜John McDermott｜AAAI-80 Proceedings｜1980｜https://cdn.aaai.org/AAAI/1980/AAAI80-076.pdf ／②The Quest for Artificial Intelligence｜Nils J. Nilsson｜Cambridge University Press（著者公開 PDF）｜2009（2010）｜http://ai.stanford.edu/%7Enilsson/QAI/qai.pdf （§18.2, p.301）
- 関連ノード：con.symbolic-and-statistical-ai（新規候補 evt.expert-systems）
- 補足：規則が増えるほど保守が難しくなった（「巨大な規則ベースの保守性」を論じた Soloway ら1987の論文がある。ACM の書誌ページ https://www.doi.org/10.1145/62065.62067 の参考文献で確認）。ニルソンによれば、多くのエキスパートシステム企業は、顧客が安価なハードウェアで自前のシステムを作れるようになったことなどから、廃業・買収・方針転換に至った（p.303）。

## 主張 R1-28
- 内容：日本の第五世代コンピュータ・プロジェクトは、通商産業省（MITI）が1982年に始め、新世代コンピュータ技術開発機構（ICOT、研究所長は渕一博）が推進した。目標は、論理プログラミングを用いて、高度な並列処理と知識情報処理を組み合わせることだった。成果として並列推論マシン（PIM）が作られ、最大のものは512プロセッサ（PIM/p）だった。
- ラベル：事実
- 確信度：high
- 出典：①Fifth Generation Computer Project（解説ページ）｜情報処理学会 コンピュータ博物館｜（取得 2026-12）｜https://museum.ipsj.or.jp/en/computer/other/0002.html ／②Preface（FGCS 評価ワークショップ論文集）｜内田俊一・渕一博｜ICOT（AIST AITEC アーカイブ）｜1992-08-01｜https://www.airc.aist.go.jp/aitec-icot/ICOT/Museum/FinalEval/finaleval004.html ／③Nilsson 2009 §22.1（pp.349–353）｜http://ai.stanford.edu/%7Enilsson/QAI/qai.pdf
- 関連ノード：thm.ai-history（新規候補 evt.fifth-generation）
- 補足：予算の数値は出典によって異なる。IPSJ は11年で約540億円、ニルソンは10年で約3億8,000万ドル、Nature（1992）は10年で4億ドル超とする。換算の時点・対象年数の違いによるとみられる。教材では「約500億円規模（出典により幅あり）」とし、出典を併記する。ニルソンによれば Prolog が「機械語」に位置づけられ、性能は1秒あたりの論理推論回数（LIPS）で測られた。

## 主張 R1-29
- 内容：第五世代プロジェクトの評価は分かれている。①否定的な評価：Nature（1992年3月）は、目標の1,000プロセッサに対して最大級の機械はその4分の1程度にとどまり、使える専門家が限られ、米国の研究者からは遅くて分かりにくいと評されたと報じた。ニルソンも、多くの観察者は成果の大半を「今では歴史的関心の対象にすぎない」とみなし、PIM は高速化した汎用ワークステーションに追い越されたと書いている。②肯定的・中間的な評価：1992年の評価ワークショップで、シャピロは技術目標と国際的地位向上の目標は達成されたが、国際的影響と商用応用は期待を下回ったと述べた。ティックは、海外の要約の多くが「知識工学と論理プログラミングという構想は成功、商業的に競争力あるハードウェアがないことが主な失敗」とまとめている、と記した。
- ラベル：論争
- 確信度：medium
- 出典：①Japan stubs its toes on fifth-generation computer｜D. Swinbanks, C. Anderson｜Nature 356｜1992-03-26｜https://www.nature.com/articles/356273a0.pdf ／②Ehud Shapiro の評価（FGCS 評価ワークショップ）｜ICOT アーカイブ｜1992｜https://www.airc.aist.go.jp/aitec-icot/ICOT/Museum/FinalEval/finaleval094.html ／③ICOT Evaluation Report｜Evan Tick（オレゴン大学）｜ICOT アーカイブ｜1992-06-16｜https://www.airc.aist.go.jp/aitec-icot/ICOT/Museum/FinalEval/finaleval137.html ／④Nilsson 2009 §22.1–22.2
- 関連ノード：thm.ai-history（新規候補 evt.fifth-generation）
- 補足：このプロジェクトは海外に強い反応を呼んだ（ニルソン §22.2）。米国では研究共同体 MCC（1982〜83年設立）、英国ではアルヴィー計画（1983年承認）、欧州共同体では ESPRIT（1983年）が生まれた。「日本の失敗」とだけ書かず、各国の研究政策を動かした点と、技術の方向（論理型・専用ハードウェア）が汎用機と統計的手法の流れに乗れなかった点を分けて書く。

## 主張 R1-30
- 内容：1980年代後半の後退（のちに「AIの冬」と呼ばれる）は次のように記録されている。1984年の AAAI 全国大会では「AIの『暗黒時代』」と題するパネルが開かれ、過大な期待の危険が警告された。1980年代後半には AAAI 会員数が減り（1996年までに4,000〜5,000人で横ばい）、AI企業の閉鎖が相次ぎ、DARPA の基礎AI・戦略的計算計画の予算は1987年から1989年に4,700万ドルから3,100万ドルに減った。ただしニルソンは、この冬は「一季節だけ」続いた後退で、冬眠ではなく研究継続の時期だったと評している。
- ラベル：事実（会員数・予算など）／論争（深刻さの評価）
- 確信度：medium（ニルソンの教科書的な通史。DARPA の数値は Roland の研究からの孫引き）
- 出典：①The Quest for Artificial Intelligence｜Nils J. Nilsson｜Cambridge University Press（著者公開 PDF）｜2009｜http://ai.stanford.edu/%7Enilsson/QAI/qai.pdf （§24.4 pp.408–409、§23.4 pp.373–374）／②Between the Booms: AI in Winter（コラム）｜Communications of the ACM｜（著者・日付はページで確認できず）｜https://cacm.acm.org/opinion/between-the-booms-ai-in-winter
- 関連ノード：thm.ai-history（新規候補 evt.ai-winters）
- 補足：CACM のコラムによれば、AI学会の参加者数は1986年をピークに急減し、1999年ごろに底を打った。ただし教員の大量離職はなく、確率的手法やニューラルネットの研究は「AI」ではなく「機械学習」の名で続いた。「冬」という語を誰が作ったかは今回の出典では確認できず、教材では断定しない【未確認：通説ではミンスキーとシャンクの名が挙がる】。冬の時期区分（第1次：1970年代半ば、第2次：1980年代末〜1990年代前半）は通説であり、国や資金源によって異なる。教材では「論争的な区切り」として示す。

---

## F. 統計的手法への転換

## 主張 R1-31
- 内容：IBM のブラウンらは1990年、翻訳を統計的に行う方法を提案した（Computational Linguistics 16(2): 79–85）。言語モデル（2語の連なり＝バイグラム）と翻訳モデルの確率の積を最大にする文を探す方式で、パラメータはカナダ議会の英仏議事録から取り出した約300万の文対から推定した。試験で翻訳した73文のうち、許容できる翻訳は48%だった。
- ラベル：事実
- 確信度：high
- 出典：A Statistical Approach to Machine Translation｜P. F. Brown, J. Cocke, S. A. Della Pietra, V. J. Della Pietra, F. Jelinek, J. D. Lafferty, R. L. Mercer, P. S. Roossin｜Computational Linguistics 16(2): 79–85｜1990｜https://aclanthology.org/www.mt-archive.info/CL-1990-Brown.pdf （書誌：https://aclanthology.org/J90-2002/）
- 関連ノード：con.symbolic-and-statistical-ai
- 補足：48%の内訳は、完全一致5%、言い換え25%、別の正当な訳18%。誤訳15%、非文法的37%だった。翻訳者が出力を修正するのに必要な打鍵は、一から訳すより約60%少なかった。文法規則を人が書く方式から、大量の対訳データで確率を推定する方式への転換を示す論文であり、シャノンの n-gram（R1-10）の延長線上にある。

## 主張 R1-32
- 内容：「語の意味は、その語が使われる文脈の分布から分かる」という分布仮説には二つの源流がある。ハリス（1954「分布構造」、雑誌 Word）は、意味を参照せずに、コーパスにおける要素の分布から言語の構造を見出せると論じた。ファース（1957）は「語はその仲間によって知られる」（"You shall know a word by the company it keeps"）と述べた。ブルニラとラヴィオレットは、ファースの「文脈」は社会的な状況まで含む広いもので、ハリスの形式的な体系とは異なる、と指摘している。そのうえで、自然言語処理はファースの標語を引用しながら、実際にはハリスの形式的なアプローチに従ってきたと論じる。
- ラベル：事実（両者の主張）／論争（解釈・系譜）
- 確信度：high（論文の内容）、medium（系譜の解釈）
- 出典：What company do words keep? Revisiting the distributional semantics of J.R. Firth & Zellig Harris｜Mikael Brunila, Jack LaViolette｜Proceedings of NAACL 2022, pp.4403–4417｜2022｜https://aclanthology.org/2022.naacl-main.327 （本文：https://arxiv.org/pdf/2205.07750）
- 関連ノード：con.symbolic-and-statistical-ai（新規候補 thy.distributional-hypothesis）
- 補足：ハリスとファースの原典は今回開いていないため、引用は Brunila & LaViolette 経由である。言語学（構造主義）と統計的学習が合流した地点として、学問の合流の例になる。

## 主張 R1-33
- 内容：ミコロフらは2013年、大量のデータから語のベクトル表現を効率よく学習する二つのモデル構造を提案した（いわゆる word2vec）。16億語のデータから1日足らずで高品質なベクトルを学習でき、語の統語的・意味的な類似度の試験で当時最高の性能を示した、と報告している。
- ラベル：事実
- 確信度：high
- 出典：Efficient Estimation of Word Representations in Vector Space｜T. Mikolov, K. Chen, G. Corrado, J. Dean｜arXiv:1301.3781｜2013-01（v3 2013-09）｜https://arxiv.org/abs/1301.3781
- 関連ノード：con.symbolic-and-statistical-ai／evt.deep-learning
- 補足：二つの構造の名称（CBOW／Skip-gram）は要旨ページでは確認していない【未確認：本文で確認可能】。分布仮説（R1-32）をニューラルネットで実装したもの、と位置づけられる（解釈）。

---

## G. 深層学習の転機（2009〜2017年）

## 主張 R1-34a
- 内容：デンらは2009年、WordNet の名詞の概念（約8万）の大半にそれぞれ500〜1000枚の画像を割り当てる大規模画像データベース ImageNet を提案した。論文時点の規模は5,247概念・320万枚で、画像の選別にはクラウドソーシング（Amazon Mechanical Turk）で人の確認と投票を使った。
- ラベル：事実
- 確信度：high
- 出典：ImageNet: A Large-Scale Hierarchical Image Database｜J. Deng, W. Dong, R. Socher, L.-J. Li, K. Li, L. Fei-Fei｜CVPR 2009｜2009｜https://wordnet.cs.princeton.edu/papers/imagenet_cvpr09.pdf
- 関連ノード：evt.deep-learning（新規候補 evt.imagenet）
- 補足：深層学習の進展には、アルゴリズムだけでなく、データ（ImageNet）、計算資源（GPU）、安価な人手のラベル付け（クラウドソーシング）が必要だった。「データの労働」の側面も教材で触れられる。

## 主張 R1-34b
- 内容：クリジェフスキー、サツケヴァー、ヒントンは2012年、5層の畳み込み層と3層の全結合層を持つ深いCNN（約6,000万パラメータ）で ImageNet を分類した。学習には NVIDIA GTX 580（3GB）2枚を使って5〜6日かかった。ILSVRC-2012 では7つのCNNを組み合わせて上位5位誤り率15.3%を記録し、2位の26.2%を大きく引き離した。ReLU（学習が数倍速い活性化関数）とドロップアウト（過学習を抑える正則化）を用いた。
- ラベル：事実
- 確信度：high
- 出典：ImageNet Classification with Deep Convolutional Neural Networks｜A. Krizhevsky, I. Sutskever, G. E. Hinton｜Advances in Neural Information Processing Systems 25（NIPS 2012）｜2012｜https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html （本文：https://courses.cs.duke.edu/fall16/compsci527/papers/Krizhevsky%20et%20al%20DNN%20ImageNet%202012.pdf）
- 関連ノード：evt.deep-learning／con.gpu-compute
- 補足：要旨にある数値（上位5位誤り18.9%）は ILSVRC-2010 のテストデータでの値で、15.3%（2012年コンテスト、7モデルの組み合わせ）とは別である。混同しないこと。

## 主張 R1-34c
- 内容：DeepMind のシルバーらは2016年1月の Nature（529: 484–489）で、囲碁AI AlphaGo を報告した。打つ手を選ぶ「方策ネットワーク」と局面を評価する「価値ネットワーク」を、人間の棋譜による教師あり学習と自己対戦による強化学習で訓練し、モンテカルロ木探索と組み合わせた方式である。他の囲碁プログラムに495戦494勝し、欧州王者の樊麾（ファン・フイ）に5戦全勝した。論文は、コンピュータがプロ棋士に勝ったのは初めてで、少なくとも10年先と考えられていた、と述べた。2016年3月、ソウルでの五番勝負では、AlphaGo が李世乭（イ・セドル）に4勝1敗で勝った。李は第4局で勝っている。
- ラベル：事実
- 確信度：high
- 出典：①Mastering the game of Go with deep neural networks and tree search｜D. Silver ほか｜Nature 529: 484–489｜2016-01-28｜https://www.cs.princeton.edu/courses/archive/spring16/cos598F/Google-go-nature16.pdf ／②Nature ニュース記事（AlphaGo 対 李世乭）｜Nature｜2016-03｜https://www.nature.com/doifinder/10.1038/nature.2016.19575
- 関連ノード：evt.deep-learning（新規候補 evt.alphago）
- 補足：AlphaGo は深層学習・強化学習・探索（古典的AI）を組み合わせたものであり、「記号AI対ニューラルネット」の二分法では捉えきれない例として使える。

## 主張 R1-34d
- 内容：ヴァスワニら8人は2017年6月、再帰（RNN）や畳み込みを使わず、注意機構（attention）だけで系列を変換するモデル Transformer を提案した（"Attention Is All You Need"）。並列化しやすく学習が速い。WMT 2014 英独翻訳で BLEU 28.4（従来最高を2以上上回る）、英仏翻訳で単一モデルとして BLEU 41.8 を、8枚のGPUで3.5日の学習で達成した。
- ラベル：事実
- 確信度：high
- 出典：Attention Is All You Need｜A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, Ł. Kaiser, I. Polosukhin｜arXiv:1706.03762（NeurIPS 2017）｜2017-06-12｜https://arxiv.org/abs/1706.03762 （既存 src.vaswani2017）
- 関連ノード：evt.transformer
- 補足：arXiv のページは掲載会議を記載していない（NeurIPS 2017 掲載は【未確認】だが通説）。既存ノード evt.transformer の「大規模言語モデルの基盤になった」は2017年時点の事実ではなく、その後の展開に基づく評価である。時点を分けて書くこと。

---

## H. 評価の制度化：チューリング賞とノーベル賞

## 主張 R1-35
- 内容：ACM は2019年3月27日、2018年度チューリング賞をベンジオ、ヒントン、ルカンの3人に授与すると発表した。授賞理由は、深層ニューラルネットワークを計算の重要な構成要素にした概念的・工学的な突破口である。賞金は100万ドル（Google が支援）。
- ラベル：事実
- 確信度：high
- 出典：ACM Announces 2018 Turing Award Recipients｜ACM（Bulletin）｜2019-03｜https://www.acm.org/articles/bulletins/2019/march/turing-award-2018
- 関連ノード：evt.deep-learning
- 補足：発表時の所属は、ベンジオがモントリオール大学・Mila、ヒントンが Google・Vector Institute・トロント大学名誉教授、ルカンがニューヨーク大学・Facebook。ACM のプレスリリース本体（"Fathers of the Deep Learning Revolution…"）はサイトのエラーで開けなかった。

## 主張 R1-36
- 内容：2024年のノーベル物理学賞は、ホップフィールド（プリンストン大学）とヒントン（トロント大学）に半分ずつ授与された。授賞理由は「人工ニューラルネットワークによる機械学習を可能にする基礎的な発見と発明」。ホップフィールドは1982年、多数の小さな部分が全体を形づくるという物理学のモデルを用いてパターンを蓄え想起する網を考案し、ヒントンは1983〜85年に統計物理学の道具を使ってボルツマン機械を作った。同年のノーベル化学賞は、半分がベイカー（計算によるタンパク質設計）、残り半分がハサビスとジャンパー（タンパク質構造予測）に授与された。ハサビスとジャンパーは2020年に AlphaFold2 を発表し、既知のほぼすべてのタンパク質の構造予測に使われている。
- ラベル：事実
- 確信度：high
- 出典：①Geoffrey Hinton – Facts｜Nobel Prize Outreach｜nobelprize.org｜2024｜https://www.nobelprize.org/prizes/physics/2024/hinton/facts/ ／②John J. Hopfield – Facts｜nobelprize.org｜2024｜https://www.nobelprize.org/prizes/physics/2024/hopfield/facts/ ／③Nobel Prize in Chemistry 2024（summary）｜nobelprize.org｜2024｜https://nobelprize.org/prizes/chemistry/2024/summary/ ／④Demis Hassabis – Facts｜nobelprize.org｜2024｜https://www.nobelprize.org/prizes/chemistry/2024/hassabis/facts/
- 関連ノード：evt.deep-learning（新規候補 evt.nobel-2024-ai）
- 補足：物理学賞の授賞については「ニューラルネットは物理学か」という議論が当時あった【未確認：出典未確認。報道ベースなら confidence: low】。教材では、物理学（統計力学）・計算機科学・生物学（構造生物学）の合流を制度が認めた例として示すのが適切。ハサビスの受賞時の所属は Google DeepMind（ロンドン）。

（注：R1-01〜R1-33、R1-34a〜d、R1-35・R1-36 で、主張は合計39件。依頼の目安「35件程度」を少し超えたが、範囲1〜8をすべて覆うため残した。統合時に削るなら R1-04・R1-12・R1-24 の優先度が低い。）

---

## 担当範囲で見つけた、地図にない重要な概念（新規ノード候補）

| 仮ID | 名称 | level（案） | 親 | 根拠 |
|---|---|---|---|---|
| evt.turing-test | チューリング1950と模倣ゲーム | 3 | thm.ai-history | R1-08 |
| evt.mcculloch-pitts | 人工ニューロンの論理モデル（1943） | 3 | evt.computation-theory | R1-11 |
| thy.cybernetics | サイバネティクス（制御と通信、フィードバック） | 3 | thm.computation | R1-12, R1-15 |
| con.statistical-language-model | 統計的言語モデル（n-gram から LLM へ） | 3 | thm.computation／thm.ai-practice | R1-10, R1-31 |
| evt.perceptron | パーセプトロンとその論争（1958〜69） | 3 | con.symbolic-and-statistical-ai | R1-17, R1-18 |
| evt.backpropagation | 誤差逆伝播法（先行研究と1986年の普及） | 3 | thm.ai-history | R1-19, R1-21, R1-22 |
| evt.cnn | 畳み込みネットの系譜（ネオコグニトロン1980→LeCun 1989→AlexNet 2012） | 3 | evt.deep-learning | R1-20, R1-23, R1-34b |
| evt.ai-winters | AIの期待と失望の周期（ライトヒル1973、1980年代末） | 3 | thm.ai-history | R1-25, R1-26, R1-30 |
| evt.expert-systems | エキスパートシステムの盛衰（R1/XCON） | 3 | con.symbolic-and-statistical-ai | R1-27 |
| evt.fifth-generation | 第五世代コンピュータ・プロジェクト（1982〜92） | 3 | thm.ai-history | R1-28, R1-29 |
| thy.distributional-hypothesis | 分布仮説（ハリス1954、ファース1957） | 3 | thm.computation | R1-32 |
| evt.imagenet | ImageNet（データ基盤とクラウドソーシング） | 3 | evt.deep-learning | R1-34a |
| evt.alphago | AlphaGo（深層学習＋強化学習＋探索） | 3 | evt.deep-learning | R1-34c |
| evt.hopfield-network | ホップフィールド網（物理学とニューラルネットの合流） | 3 | evt.deep-learning | R1-24, R1-36 |
| evt.nobel-2024-ai | 2024年ノーベル物理学賞・化学賞とAI | 3 | evt.deep-learning | R1-36 |
| con.hype-cycle-funding | 期待・資金・評価報告の連鎖（AI研究の「冬」の仕組み） | 2 | thm.ai-history | R1-25〜R1-30（論争ノードとして） |

## 既存ノードの誤りの疑い

1. **evt.dartmouth**（「1956年、研究分野が形成された」）：単純化しすぎ（R1-16）。語は1955年8月31日付の提案書で作られた。1956年の会は出入り自由の研究会で、分野の形成はその後の制度化を含む過程である。提案書は「ニューロン網」も研究テーマに含んでいた。要旨の修正を提案する。
2. **evt.transformer**（「2017年…大規模言語モデルの基盤になった」）：2017年の出来事と、その後の評価が一文に混ざっている。「2017年に提案された。その後、大規模言語モデルの基盤として広く使われるようになった」のように時点を分けるべき（R1-34d）。
3. **evt.computation-theory**（「20世紀前半…神経科学が発展した」）：内容は誤りではないが、合流の中身（チューリング1936／1950、シャノン1948、マカロック＝ピッツ1943、ウィーナー1948）が要約から見えない。とくに1950年は「20世紀前半」の境界にあたる。子ノードへの分割を推奨する。
4. **con.symbolic-and-statistical-ai**（「1960〜2000年代…並行して発展した」）：「並行」は妥当だが、資金と注目の配分は大きく偏り、論争（パーセプトロン論争、R1-18）や「冬」（R1-30）があった。対等な並行ではなかったことを補足すべき。また、統計的機械翻訳（1990）や分布仮説（1950年代）を考えると、「統計」側の起点は1960年代より前（シャノン1948）にさかのぼる。
5. **evt.deep-learning**（「2010年代、GPU・データ・計算資源の進歩により…」）：原因を技術資源に限っている。誤差逆伝播法（1986）・CNN（1980/1989）など、数十年前からのアルゴリズムの蓄積と、ImageNet のような人手のラベル付けの基盤（R1-34a）を加えるべき。単一原因化を避ける（品質基準 §3-4）。
6. **既存資料 src.dartmouth-ai**（home.dartmouth.edu）：今回はアクセスできず、内容を再確認できなかった。次回の Verifier で再確認が必要。

## 出典に関する注意（Verifier 向け）
- MIT Libraries の Cybernetics 解説ページの「Deep Thought が1996年にカスパロフに勝った」は誤りの疑いがある（R1-12 補足）。
- SEP（Hodges, 2006版）では Mind の巻が「50」となっているが、一般には59巻（R1-08 補足）。原典で要確認。
- 第五世代の予算は出典によって 約540億円（11年）／約3.8億ドル／4億ドル超 と幅がある（R1-28 補足）。
- AlexNet の誤り率は、2010年データ（18.9%、要旨）と2012年コンテスト（15.3%、7モデル）を混同しないこと。
