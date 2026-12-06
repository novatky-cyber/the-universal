# 教材本文の照合（2回目）：lesson_a.md（前編）

- 照合者：Verifier（1回目の主張検証と同じ検証役。教材の作成には関与していない）
- 照合日：2026-12-06
- 方法：本文の、数値・年代・人名・固有名詞・因果の向きを含む文を拾い、claims_A.md（R1・C）と verification_A.md の判定・修正案、および出典と照らした。作成者が申告した、主張リストにない記述 (a)〜(g) は、1回目に開いた資料で確かめた。新たに開いたのは国務省の2ページ（コンゴ、朝鮮戦争）だけ。Web 検索は上限に達していたため、新たな検索はしていない。
- R2 系（4.10〜4.12 の国連・ブレトンウッズ・脱植民地化・冷戦の大半）は別の検証役の担当なので、判定の対象にしていない。気づいた点だけを末尾の参考欄に書いた。

## 1回目の修正案の反映状況

R1-03・R1-05・R1-08・R1-09・R1-14・R1-18・R1-27・R1-31・R1-36・R1-37・C-02 の修正案は本文に反映されていた。R1-05 のインフルエンザの留保、R1-27 の「推計者と方法は記事に示されていない」、R1-37 の表の書き換えも反映されている。
反映が不完全なものは次の3件。
1. R1-34：出典の年が2011のまま。書評の公開日は2016年。data/sources.json の `src.lawson-bloodlands-review` の year を直す必要がある。
2. R1-20：「共通点としてはっきりしているのは」が残っている。
3. R1-22：大テロルの決議の数え方が変わり、誤りが入った（下表 4.5）。

## 照合表

| 箇所（節） | 判定 | 理由 | 修正案 | 資料 |
|---|---|---|---|---|
| 4.1 ミッター | 確認済み | 1937年起点と「日本が中国を屈服させられなかったことが中心的な要因」はオックスフォード大学のページと一致する。{理論} も適切。 | — | https://www.politics.ox.ac.uk/publication/chinas-war-japan-1937-1945-struggle-survival |
| 4.1 呼称の段落 | 確認済み | 庄司（2019）と一致する。「1980年代半ばに提起」は1984年12月（副島）・1985年8月（木坂）と合う。{論争} も適切。 | — | https://www.nids.mod.go.jp/publication/commentary/pdf/commentary107.pdf |
| 4.1 (a)「この教材は範囲を明示したうえで『アジア・太平洋戦争』を使います」 | 確認済み（編集上の選択） | 事実の主張ではなく、教材の用語の選択の表明であり、出典もラベルも不要。直前の段落で呼称の論争を併記しており、品質基準（呼称の価値判断の明示）に合う。ただし出典（庄司）が示すとおり、対象期間（1941年以降か、1931年・1937年以降か）は論者で異なる。そのため「範囲を明示したうえで」と言うなら、どの範囲で使うのかを本文に書く必要があるが、まだ書かれていない。 | 「この教材は『アジア・太平洋戦争』を、1931年の満州事変から1945年の敗戦までの日本の戦争全体を指す語として使います（1941年以降に限る用法もあります）。」のように範囲を一文で示す（範囲の選び方は編集判断なので、どちらでもよい）。 | https://www.nids.mod.go.jp/publication/commentary/pdf/commentary107.pdf |
| 4.2 開戦原因の①〜⑤ | 確認済み | モンバウアーの整理と一致する。 | — | https://www.open.edu/openlearn/history-the-arts/history/world-history/the-debate-on-the-origins-the-first-world-war |
| 4.2 クラークと書評 | 確認済み | R1-03 の修正案どおり（ケネディの批判は一般的な批判として書かれている）。 | — | https://www.timeshighereducation.com/books/the-sleepwalkers-how-europe-went-to-war-in-1914/421230.article |
| 4.2 総力戦の仕組み | 確認済み | 出典と一致する。「税はわずかしか賄わなかった」は本文から落ちているが、誤りではない。{事実}／{理論} の分け方も適切。 | — | https://www.britannica.com/topic/20th-century-international-relations-2085155/War-mobilization-at-home-and-abroad |
| 4.2 死者の推計 | 確認済み | R1-05 の修正案どおり（インフルエンザを含むことを明記）。 | — | https://www.britannica.com/event/World-War-I/Killed-wounded-and-missing |
| 4.2 インド兵・中国人労働者 | 確認済み | NAM の約140万人、Calvo & Bao の約14万〜32万人・2000人以上と一致する（C-02 の修正案どおり）。 | — | https://www.nam.ac.uk/whats-on/british-indian-army-soldiers-first-world-war ／ https://apjjf.org/?p=4678 |
| 4.2 アルメニア人のジェノサイド | 確認済み | USHMM と一致する（「イスラームに改宗」も反映）。見出しの「ジェノサイド」は USHMM の項目名と同じ。トルコ政府が認定を否定していることは書いておらず、未確認の記述が入っていない点も適切。 | — | https://encyclopedia.ushmm.org/content/en/article/the-armenian-genocide-1915-16-overview |
| 4.3 ロシア革命 | 確認済み | R1-08 の修正案どおり（二重権力の記述を外し、退位日を新暦3月15日とした）。 | — | https://www.britannica.com/place/Soviet-Union/Lenin-and-the-Bolsheviks ／ https://www.britannica.com:443/biography/Nicholas-II-tsar-of-Russia/Abdication-and-death |
| 4.3 ソ連の成立と「離脱の自由は1991年の解体の場面で意味を持つことになります（4.12節）」 | 修正要 | 前半は R1-09 の修正案どおり。後半は出典のない解釈で、しかも 4.12 の「終わり」の段落は第26条にも離脱の自由にも触れていない。本文の中で約束した参照先がない。1991年の解体で条約上の離脱権がどう使われたかは、今回どの資料でも確認していない。 | 後半を削る。残す場合は {理論}（または「本教材の見方」）を付け、4.12 に、条文と実際の解体（各共和国の独立宣言と12月の CIS 協定）の関係を、出典つきで一文入れる。 | https://soviethistory.msu.edu/1921/transcaucasia/transcaucasia-texts/formation-of-the-ussr/ |
| 4.3 国際連盟（R2 系の出典） | 確認済み（参考） | 1回目に同じページで照合した内容と一致する（R1-10）。 | — | https://history.state.gov/milestones/1914-1920/league |
| 4.3 賠償とケインズ | 確認済み | 「欠陥のある、または不完全な成功」「恐らく誤っていた」が反映されている。細部：これはアーウィン個人の要約というより、アーウィンが書評で紹介した論集の評価。「経済学者アーウィンは……まとめています」でも許容範囲。 | （任意）「アーウィンは書評で、論集の評価を……とまとめています」 | https://www.imf.org/en/publications/fandd/issues/2024/06/book-reviews-lessons-from-keynes-douglas-a-irwin/index.md |
| 4.3 ウィルソンの瞬間 | 確認済み | マネラと一致する。事実と解釈の {事実}／{理論} の分け方も適切。 | — | https://manela.scholars.harvard.edu/resource/manelasjeaspdf |
| 4.3 (b)「日本はこの場面で、民族自決の約束から外された側ではなく、権益を得た側にいました」 | 修正要（軽微） | 内容は出典で支えられる。マネラの論文は、講和会議がドイツの山東権益を日本に与えたこと、三・一運動を日本の植民地当局が弾圧したことを書いている。ただし本文の文には出典もラベルもない。また日本は、自ら提出した人種平等提案が退けられた側面も持つ（R1-12 の補足では【未確認】）。「外された側ではなく」と言い切ると、その面が見えなくなる。 | 「日本はこの場面で、戦勝国として山東のドイツ権益を得、朝鮮の独立運動を弾圧する植民地支配国の側にいました[[src:manela2009-march-first]]。{事実}」とし、「外された側ではなく」の対比は削るか、人種平等提案を出典つきで確認できた場合だけ加える。 | https://manela.scholars.harvard.edu/resource/manelasjeaspdf |
| 4.4 アイケングリーン、アイケングリーン＝サックス | 確認済み | 一致する。近隣窮乏化の面がたとえの限界に移されている点もよい。 | — | https://www.nber.org/books-and-chapters/golden-fetters-gold-standard-and-great-depression-1919-1939 ／ https://www.nber.org/papers/w1498 |
| 4.4 FRB・バーナンキ | 確認済み | R1-14 の修正案どおり（「主要な要因」）。 | — | https://www.federalreservehistory.org/essays/great-depression ／ https://www.nber.org/papers/w4814 |
| 4.4 キンドルバーガー | 確認済み | 一致する。 | — | https://www.rieti.go.jp/en/special/p_a_w/017.html |
| 4.4 失業：米国・ドイツの数値 | 確認済み | 1283万人・1064万人・約560万人は一致する。ただし「救済事業の労働者を失業者に数えるかで」の段落では、どちらの系列がどちらかが分かりにくい。 | 「（1933年の失業者は、救済事業の労働者を失業者に数える労働統計局の系列で1283万人、就業者に数える系列で1064万人）」 | https://www.bls.gov/opub/mlr/2026/article/private-sector-estimates-of-unemployment-in-the-1930s-and-the-development-of-official-labor-force-statistics.htm |
| 4.4 ゴードンのドイツの回復 | 修正要（ラベル） | 数値（25%→5%未満、80%超）は一致する。しかし回復の原因を財政拡大に帰すのはゴードンの解釈であり、{事実} は強すぎる。出典は「貨幣でまかなった財政拡大（money-financed）」と書いている。 | 文末のラベルを {理論} にし、「貨幣でまかなった財政拡大」とする。または数値の文に {事実} を、原因の文に {理論} を分けて付ける。 | https://www.nber.org/papers/w14560.pdf |
| 4.4 キングら | 確認済み | 一致する。ラベルは {理論} でもよいが、{論争} も許容範囲。 | — | https://gking.harvard.edu/publication/ordinary-economic-voting-behavior-in-the-extraordinary-election-of-adolf-hitler/ |
| 4.5 「全体主義」の語源 | 確認済み | R1-18 の修正案どおり。 | — | https://www.bpb.de/apuz/29513/der-totalitarismusbegriff-im-wandel?p=all ／ https://www.britannica.com/summary/totalitarianism |
| 4.5 アーレント | 確認済み | SEP と一致する。 | — | https://plato.stanford.edu/entries/arendt/ |
| 4.5 ファシズムの定義 | 修正要（軽微） | 「共通点としてはっきりしているのはマルクス主義への敵対」は、Britannica が共通の特徴の最初に挙げているだけで、「最もはっきりした」とは書いていない（1回目の R1-20 の注記が反映されていない）。 | 「Britannica が共通の特徴の最初に挙げるのはマルクス主義への敵対で、左派への準軍事的な暴力を伴いました」 | https://www.britannica.com/topic/fascism/Common-characteristics-of-fascist-movements |
| 4.5 日本はファシズムだったか | 確認済み | ウィルソン（1968）の要旨・注と一致する。 | — | https://www.cambridge.org/core/journals/comparative-studies-in-society-and-history/article/abs/new-look-at-the-problem-of-japanese-fascism/0637B2393A57197E1973D473E43474C4 |
| 4.5 スターリン期の飢饉 | 修正要（軽微） | 数値は一致する。ただし「大部分（最大92%）」の「大部分」は、上限の概算（回帰からの計算）を強めて言い換えている。また、回帰による原因の推計に {事実} を付けるのは強い。 | 「……穀物調達の偏りが、ウクライナの飢饉死の最大92%を説明すると推計しました（回帰分析からの概算）」とし、死者数の文に {事実}、原因の推計の文に {理論} を付ける。 | https://www.nber.org/system/files/working_papers/w29089/w29089.pdf |
| 4.5 大テロル「一つの政治局決議だけで」 | 修正要 | 出典（Hahn 1998）によれば、約2万3000人・約5万1000人は1937年7月10日の複数の決議と7月11日の決議の合計で、「一つの決議」の数ではない。主張（R1-22）は「政治局決議（1937年7月10〜11日）だけで」と正しく書いていたが、本文で数字の意味が変わった。 | 「1937年7月10〜11日の一連の政治局決議だけで、約2万3000人の銃殺と約5万1000人の収容所送りが決められました」 | https://www.hoover.org/research/documents-terror |
| 4.5 よくある誤解の囲み | 確認済み | Gomstyn（2004）と一致する。4.8 に「多頭支配」の記述があり、参照先もある。 | — | https://www.chronicle.com/article/where-the-cold-war-still-rages/ |
| 4.6 満州事変〜盧溝橋・南京陥落 | 確認済み | Britannica と一致する。1933年3月の連盟脱退は nippon.com でも確認した。 | — | https://www.britannica.com/event/Mukden-Incident ／ https://nippon.com/en/in-depth/d00815 |
| 4.6 (c)「二・二六事件は鎮圧されたが、陸軍の発言力はかえって強まった」 | 修正要（出典の付け方） | 内容は支えられる。Britannica は、1936年2月の反乱が過激派の頂点となり、陸軍統制派による権力掌握につながったと書く。国立国会図書館は、鎮圧後の粛清で統制派が軍の主導権を握ったと書く。ただし本文の文には出典がなく、直後の出典（日中戦争の項）はこの内容を支えていない。「発言力」はやや曖昧。 | 「1936年2月の陸軍青年将校の反乱（二・二六事件）は鎮圧されましたが、その後の粛清を通じて陸軍の統制派が主導権を握り、陸軍の政治への影響力はかえって強まりました[[src:britannica-japan-road-wwii]]。{事実}」（国立国会図書館の「近代日本人の肖像」等の解説も、出典として追加できる） | https://www.britannica.com/place/Empire-of-Japan/The-road-to-World-War-II ／ https://ndl.go.jp/modern/e/cha4/description07.html |
| 4.6 膨張の背景 | 確認済み | 一致する。細部：Britannica は「高橋是清の金融政策と、その死による拡張的な支出への歯止めの喪失」を挙げている。「恐慌下の財政政策」でも誤りではない。 | （任意）「高橋是清の金融・財政政策と、その死後の軍事支出の拡大」 | https://www.britannica.com/place/Empire-of-Japan/The-road-to-World-War-II |
| 4.6 南京事件・慰安婦 | 確認済み | 日中歴史共同研究、外務省 Q&A、河野談話と一致する。ラベルの分け方（数は {論争}、政府の見解は {事実}）も適切。 | — | https://www.mofa.go.jp/mofaj/files/100512970.pdf ／ https://www.mofa.go.jp/mofaj/area/taisen/qa/index.html ／ https://www.mofa.go.jp/mofaj/area/taisen/kono.html |
| 4.6 日本の被害 | 確認済み | 厚労省・総務省と一致する。「約80万人」は計算値として括弧で示されている。細部：空襲は「3月9日深夜〜10日」が出典の書き方。 | （任意）「1945年3月10日未明の東京への空襲」 | https://www.mhlw.go.jp/stf/houdou_kouhou/kouhou_shuppan/magazine/202208_00001.html ／ https://www.soumu.go.jp/main_sosiki/daijinkanbou/sensai/situation/state/kanto_11.html |
| 4.6 橋本明子 | 確認済み | シートンの書評と一致する。{理論} も適切。 | — | https://pacificaffairs.ubc.ca/?p=8940 |
| 4.7 総数・博物館の表 | 確認済み | 一致する（中国5000万の注記を使っていない点もよい）。 | — | https://britannica.com/question/How-many-people-died-during-World-War-II ／ https://www.nationalww2museum.org/students-teachers/student-resources/research-starters/research-starters-worldwide-deaths-world-war |
| 4.7 ソ連の死者 | 確認済み | ハリソンと一致する。 | — | https://warwick.ac.uk/fac/soc/economics/research/centres/cage/manage/publications/332-2017_harrison.pdf |
| 4.7 中国 | 確認済み（出典の題名に注意） | R1-27 の修正案どおり。ただし data/sources.json の ID と題名（`src.japantimes2013-mitter`、「書評」）は、本文で「ミッターの書評」と読める。閲覧できた本文ではミッターとの関係を確認できていない。 | sources.json の note に「閲覧できた本文にミッターの名なし。数値の推計者は不明」と記す（ID は変えなくてよい）。 | https://www.japantimes.co.jp/culture/2013/08/24/books/book-reviews/chinas-contribution-to-japans-defeat |
| 4.7 ベンガル飢饉・ティアロイエ | 確認済み | C-04・C-03 と一致する。ラベルも適切。 | — | https://www.aljazeera.com/amp/news/2019/4/1/churchills-policies-to-blame-for-1943-bengal-famine-study ／ https://www.aljazeera.com/news/2024/12/1/senegal-seeks-answers-80-years-after-french-colonial-massacre-of-soldiers |
| 4.8 (d) 要点「この出来事が『集団を破壊する罪』という新しい法の概念を生みました」、まとめ「ジェノサイドという語と条約は、この経験から生まれ」 | 修正要 | 因果を単純化しすぎている。本文自身の 4.2 が書くとおり、USHMM によれば、レムキンが集団を法で守る考えを持ったきっかけはオスマン帝国のアルメニア人に対する犯罪の報道だった。語を作ったのは1944年で、ナチの占領支配の分析の中だった（『占領下ヨーロッパにおける枢軸の支配』）。ホロコーストは語と条約の成立を決定的に後押ししたが、「この出来事が概念を生んだ」とすると 4.2 と食い違い、アルメニア人の事例が消える。 | 要点：「レムキンは、アルメニア人の虐殺の報道をきっかけに集団を法で守る考えを持ち、ナチの占領支配を前に1944年に『ジェノサイド』という語を作りました。ホロコーストの経験を経て、この概念は1948年の条約になりました。」 まとめ：「ジェノサイドという語と条約は、アルメニア人の虐殺からナチの犯罪までの経験を背景に生まれ、その狭さも批判されている。」 | https://encyclopedia.ushmm.org/content/en/article/coining-a-word-and-championing-a-cause-the-story-of-raphael-lemkin ／ https://encyclopedia.ushmm.org/content/en/article/the-armenian-genocide-1915-16-overview |
| 4.8 犠牲者の数 | 確認済み | R1-31 の修正案どおり。 | — | https://encyclopedia.ushmm.org/content/en/article/documenting-numbers-of-victims-of-the-holocaust-and-nazi-persecution |
| 4.8 意図派と機能派、まとめの「総合に向かった」 | 確認済み（留保を残す） | モムゼンの証言と一致する。ただし「対立はほぼ解消」は機能派の当事者一人の見方。本文は「モムゼンは……と述べています」と帰属させているので問題はない。まとめの「総合に向かった」は断定に近い。 | （任意）まとめを「……の論争を経て、総合に向かったとする見方がある」とする。 | https://www.yadvashem.org/articles/academic/an-interview-with-hans-mommsen.html |
| 4.8 レムキンと条約、シャバス | 確認済み | 一致する。 | — | https://legal.un.org/avl/HA/cppcg/cppcg.html |
| 4.8 ブラッドランド | 確認済み（出典の年を直す） | 本文は一致する。出典の年（sources.json：2011）は2016の誤り（1回目の R1-34 の指摘が未反映）。 | sources.json の `src.lawson-bloodlands-review` の year を2016にする。 | https://reviews.history.ac.uk/review/2036/print |
| 4.8 植民地の暴力との比較 | 確認済み | ゲルヴァルト＝マリノフスキの要旨と一致する。 | — | https://www.cambridge.org/core/journals/central-european-history/article/hannah-arendts-ghosts-reflections-on-the-disputable-path-from-windhoek-to-auschwitz/A32FF8D3C3F0741055EC861BDBAB73A6 |
| 4.9 開発・被害 | 確認済み | DOE、広島市（1.2km は差し替えた出典）、長崎市と一致する。 | — | https://www.energy.gov/management/articles/manhattan-project ／ https://www.city.hiroshima.lg.jp/atomicbomb-peace/fukko/1026918/1020948.html ／ https://www.city.nagasaki.lg.jp/uploaded/attachment/20002.pdf |
| 4.9 論争の表・ウォーカー | 確認済み | R1-37・C-08 の修正案どおり。 | — | https://nsarchive2.gwu.edu/NSAEBB/NSAEBB162/ ／ https://muse.jhu.edu/journals/journal_of_military_history/v069/69.1walker.pdf |
| 4.10 (f) まとめ「拒否権という構造は、80年変わっていない」 | 修正要（軽微） | 常任理事国の同意投票（拒否権）の仕組み自体は1945年から変わっていない。ただし憲章第27条は1965年の改正で、理事国数の拡大に伴い必要な賛成票が7から9に変わった（本文の「9理事国」は改正後の条文）。また、中国の代表権（1971年）とロシアの継承（1991年）で拒否権を持つ国の政府は替わった。「構造は80年変わっていない」は大筋で正しいが、条文が一度も変わっていないと読める。改正の年と代表権の年は、今回は資料で照合していない（一般的な知識による）。 | 「常任理事国の拒否権の仕組みは、1945年の憲章制定から変わっていない（理事国の数と必要な賛成票は1965年の改正で増えた）」とし、改正年は憲章の資料で照合してから書く。 | https://www.un.org/en/about-us/un-charter/full-text（照合は担当の検証役に依頼） |
| 4.11 (g) 三つの型の表 | 修正要 | ①型の分け方そのものは教材の枠組み（理論）なのに、表全体に {事実} が付いている。②ケニアを「戦争型」に入れること自体は、英国政府が拷問などを認めた（2013）ことから支えられる。ただし特徴欄の「支配の回復・維持を図り、拷問や処刑が組織的に行われた」のうち、「組織的」と「処刑」は GOV.UK の声明では確認できない（声明は「拷問と虐待」）。また、ケニアの独立（1963）は緊急事態の後の交渉で決まった。一般に緊急事態は1960年1月に解除されたとされ、表と C-15 の「1952〜63」は独立までを含めた期間になっている（この解除年は今回は資料で照合していない。1回目の C-15 で見落とした点）。③交渉型の「ただし交渉の裏にも弾圧があった」には出典も例もない。 | ①表の後のラベルを「{理論}（型の分け方は本教材の整理）／{事実}（各事例の出来事。死者・移動者の数は推計で幅が大きい）」に分ける。②ケニアの例を「ケニア（1952〜60年代初めの『緊急事態』。独立は1963年、交渉による）」とし、特徴欄は事例ごとに出典で確認できる語（インドネシアの組織的な暴力＝ライデン大学の研究、アルジェリアの拷問＝Britannica、ケニアの拷問と虐待＝GOV.UK）に合わせる。③出典つきの具体例（例：カメルーン）を示せない限り、「交渉の裏にも弾圧があった」は削る。または「交渉型と戦争型の境目ははっきりしない（ケニアのように両方の要素を持つ例がある）」と言い換える。 | https://www.gov.uk/government/news/statement-to-parliament-on-settlement-of-mau-mau-claims |
| 4.12 (e) 朝鮮戦争「ソ連が安保理を欠席していたため……のちに中国軍が参戦しました」 | 修正要（出典不一致） | 内容は広く知られた事実だが、付けた出典（国務省 Short History の Korean War のページ）を開いたところ、安保理でのソ連の欠席にも中国軍の参戦にも触れていなかった。本文の文が、この出典に支えられていない。 | 安保理決議とソ連の欠席、中国軍の参戦（1950年10月）を記述する資料（国務省の Milestones の朝鮮戦争の項、国連文書など）に出典を差し替える。差し替えるまでは {事実} の文から出典 ID を外し、照合待ちとする（担当の検証役に依頼）。 | https://history.state.gov/departmenthistory/short-history/koreanwar |
| 4.12 (e) ルムンバ「独立直後に首相ルムンバが排除され、1961年1月に殺されました。米当局者は彼の排除を働きかけていました」 | 修正要（軽微） | 出典（国務省）で次を確認：9月5日にカサヴブ大統領が解任し、9月14日にモブツがクーデターを起こし、ルムンバは逮捕され1961年1月17日に殺害された。米国は彼の失脚を外交で後押しし、必要なら暗殺する計画も立てていた。本文の「排除され」は誰がどうしたかが曖昧で、米国の関与の書き方は出典より弱い。一方、殺害の実行者は出典に書かれていない。この書き方だと、読み手が米国が殺したと受け取る余地もある。 | 「コンゴでは、独立直後の1960年9月に首相ルムンバがカサヴブ大統領に解任され、モブツのクーデターの後に逮捕されて、1961年1月17日に殺害されました。米国は彼の失脚を外交で後押しし、必要なら暗殺する計画も立てていました（国務省の記述は殺害の実行者には触れていません）。」{事実} | https://history.state.gov/milestones/1961-1968/congo-decolonization |
| 4.12 インドネシア | 確認済み | C-12 と一致する。 | — | https://nsarchive.gwu.edu/briefing-book/indonesia/2017-10-17/indonesia-mass-murder-1965-us-embassy-files |
| 4.12 ギャディス | 確認済み | 書評の要約と一致する（C-13 の留保の誤りは本文に持ち込まれていない）。 | — | https://americandiplomacy.web.unc.edu/1999/04/review-of-we-now-know-rethinking-cold-war-history/ |

## 参考（R2 系で気づいた点。判定の対象外）

- 4.10 世界人権宣言：「『すべての人間（men）』を『すべての人間（human beings）』に改めさせた」は、日本語ではどちらも「すべての人間」になり、変更の意味が伝わらない。「『すべての男性（all men）』を『すべての人間（all human beings）』に」とするのがよい。
- 4.10 拒否権の用語欄の「米・英・仏・ロ・中」と第27条3項の説明は、上の (f) と合わせて確認するとよい。
- 4.11 のバンドン会議・決議1514、4.12 のマーシャル・プラン・大躍進・キューバ危機・ベトナムの数値は、今回照合していない。

## 集計

| 判定 | 件数 |
|---|---|
| 確認済み | 37 |
| 修正要 | 13 |
| 合計 | 50 |

修正要13件の内訳は次のとおり。
- 誤り・因果の取り違え：4件
  - 4.5 大テロルの「一つの決議」
  - 4.8 (d) ジェノサイド概念の起源
  - 4.12 (e) 朝鮮戦争の出典不一致
  - 4.11 (g) 型の表
- ラベル・言い回し・出典の付け方：9件
  - 4.3 離脱の自由の参照先
  - 4.3 (b)
  - 4.4 ゴードン
  - 4.5 ファシズム
  - 4.5 飢饉の「大部分」
  - 4.6 (c)
  - 4.10 (f)
  - 4.12 ルムンバ
  - sources.json の年（4.8 ブラッドランド。表では確認済みに数えたが、データの修正は必要）

申告された (a)〜(g) の判定は次のとおり。
- (a)：確認済み（範囲を一文で示すことを推奨）
- (b)(c)(f)：内容は支えられるが、表現か出典の手直しが必要
- (d)：修正要
- (e)：朝鮮戦争は出典不一致、ルムンバは精確化が必要
- (g)：修正要
