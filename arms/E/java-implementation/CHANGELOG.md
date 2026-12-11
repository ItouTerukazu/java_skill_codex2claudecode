# Changelog

## P0 R-01 normal build artifact identity（2026-12-11、Draft）

- 通常build.sh/build.ps1も候補JARを直接試験し、全既存suite成功後に再生成せず確定するよう変更。Bashの実JDK21 fixtureで旧版のclasses試験を再現し、成功3回×16入口の同一JAR digest、削除class、意図的失敗時の出力を検証。
- Windows PowerShellは静的変更のみ。実製品全CLI・共通回帰・同梱3版再受入は未実施。正式配布条件を維持。

## P0 R-01 independent Git source identity (2026-12-11、Draft)

- 既存 release-runtime-gate に読み取り専用の verify-java-source を追加。固定commit/treeの原本目録・blob、stage manifest、alias3件、lockとJAR digestを独立照合。source-onlyの配布拒否は維持。
- Node.js 22.16.0 / Git 2.47.3で既存5＋新規11テスト成功（合成Git repoと合成JAR bytes、Git replacement refsの影響排除を含む）。実配布物・全CLI/共通回帰・PowerShell組立は未実施。

## P0 R-01 staged source identity (2026-12-11、Draft)

- 既存assemblerでsource/knowledge/launcherのmanifestを作成し、原本とstageの照合、試験前後の入力一致、各JDKでの同一JAR SHA照合を必須化。provenanceへmanifest hash/件数・regression JAR hashを記録。Git revision認証とは区別。
- 現環境にはpwsh/同梱3JDKがないためこのPowerShell組立変更は静的レビューのみ。実組立・負例・法務/ホスト受入は未完了。配布ゲートは維持。

## P1 Context inheritance / latest partial regression（2026-12-11、Draft）

- Maven parent宣言・構造解析拒否をanalysis_coverageに通知。親の取得・有効版の推定はしない。既存全Context入口164条件から14条件追加し178条件成功。固定実Maven moduleと親POM/CIの明示scopeで観測比較。P0全回帰・正式配布受入は未完了。

## review follow-up R-01/R-04–05/R-07–10（2026-12-11、Draft）

- 必要時のみCLI/知識を選び、軽微変更の全工程固定を解消。単独配布の相対参照8件を固定版の任意履歴参照へ修正。ホスト評価を24→36（既存24保持、非起動8・起動4追加）。
- 過去JARの受入と現行ソースの未受入を明示。4構成比較を既存評価器で行う方針に改訂、一般知識の削減は効果測定後。実モデル/ホスト・全共通/配布再受入は未実施。配布ゲート維持。

## P1 review R-06（2026-12-11、Draft）

- 長行POMの構造化JDK観測を保持し、analysis_coverageで字句解析の省略・workflowタブ未対応を通知。探索/証跡保持とは別。新規19+既存78条件成功（JDK21、target17、局所検証）。全CLI/配布再受入は未実施。

## P1 Context: ファイル探索の不足通知（2026-12-11、Draft）

- source_coverageを追加し、ファイル探索のサイズ・深さ・symlink・読込失敗と証跡200件上限を区別。実読込を256KiB+1で制限、UTF-8不正を拒否。既存のinspect portと候補/訪問上限は維持。
- OpenJDK21・Java17 targetで追加19条件と既存59条件が成功。固定CI4原本のblob照合も再確認。実製品全体・全CLI・他OS/JDK・正式配布は未受入。

## P1 Context: 明示scope再走査の回帰受入（2026-12-11、Draft）

- 実LocalProjectSourceCatalog・DefaultTechnologySignalCatalogで合成2moduleの実ファイル探索を試験。211観測の200保持/11未収録、module b再走査で3/3回収。生成物除外、未確定状態、親・共有CIの独立確認を検証。
- 16 assertionを合成CIと固定Validator原本CIの2条件で実行し両方成功。前回の43 assertionと4原本行照合も再実行成功。全製品・全CLI・同梱JAR再受入は未実施。

## P1 Context: CI未確定候補と証跡不足（2026-12-11、Draft）

- GitHub Actionsのjava-version動的指定を未確定の観測として記録。matrixを評価せず実効版はunknown。200観測上限の欠落数・パス群・技術別確認優先度を追加。
- Java 21/--release 17の局所実行43 assertion成功、3製品4 workflowの原本SHAと独立行期待値4件一致。全CLI・製品全体・3版同梱JARの再受入は未実施。

## P2 Evidence Delta 観測証跡の監査（2026-12-11、Draft）

- 既存scoreを再利用して、観測JSONのSHA-256、独立session、課題/版/条件/判定/実測値、未実行状態を照合。欠落・改変・再使用・不正パス・過大証跡を拒否する開発用auditを追加。
- Node.js v22.16.0の合成fixture 10/10成功。実モデルの観測、効果の実測、採点の真偽は別。既存CLI・比較器・正式ホスト受入は変更なし。

## P2 Evidence Delta phase 4（2026-12-11、Draft）

- Spring RetryからFramework 7へのretry回数/回復契約、pgJDBC 42.7.14の認証・stream整合修正、JDK26 HTTP/3の5差分を追加。累計9領域28差分、評価48件（既存39保持）。実Spring/DB/QUIC/モデル比較未実施。Ontology/CLI/正式ホスト24件不変。

## P2 Evidence Delta 収録構造検査（2026-12-11、Draft）

- 索引/差分ID/根拠ラベル/評価参照を検査するリポジトリ開発用ツールを追加。既存Jackson資料のラベル不足を検出して修正。Node.js v22.16.0のfixture 7/7成功。
- 出典の意味的妥当性、モデル比較、実ライブラリ起動、全CLI/共通回帰は別の受入。

## P2 Evidence Delta phase 3（2026-12-11、Draft）

- Kafka Streams 4.3のstate offset移行/切戻し、native leak修正、共有store grouping、Boot 4.0のmapper/module、JDK27の既定GC/headerを7差分追加。累計8領域23差分、評価39件（既存27保持）。
- 固定版ソース/公式migration guideで根拠確認。JDK27は公式資料のみ。実broker/Boot/JDK27/モデル比較未実施。Ontology/CLI/正式ホスト24件不変。

## P2 Evidence Delta 比較基盤（2026-12-11、Draft）

- 既存共通比較器を再利用し、固定課題hash、条件と版の照合、反復・順序、全対の欠落/重複拒否、未実行状態、参照要/不要群の別集計を実装。実モデルの自動実行・自動採点は行わない。
- Node.js 22.16.0の独立fixture試験6件成功。共通比較器は元Git blob 2641286be511c2e5339a8931eb8fbd447a98d850と一致。正式24ホスト受入・全CLI/共通回帰は別。

## P2 Evidence Delta phase 2（2026-12-11、Draft）

- Spring Boot 4/Batch 6、Kafka StreamsのKAFKA-19668、Gradle 9、pgJDBC 42.7.15の6版差分を追加。累計7領域16差分。過去調査版42.7.13を採用推奨版としないことを明示。
- 既存16評価を保持して11追加（累計27）。公式資料・固定版原本・修正PRを確認、実外部ライブラリ/DB/broker/モデル比較は未実施。Ontology、CLI、正式受入24ケースは不変。

## P2 Evidence Delta（2026-12-11、Draft）

- Spring 6.1/6.2、Hibernate 6.6、Jackson 3.0、pgJDBC 42.7.13、Kafka Streams 3.9の10差分を固定版ソース・公式資料・修正PRから収録。一般知識の追加を除外し、SKILL.mdに条件付き索引を接続。
- 固定16シナリオを追加。独立JDK metadataプローブは8条件成功。実モデル比較と実ライブラリ/DB/brokerは未実施。既存Ontology/CLI/正式ホスト24件を維持。

## 実処理を伴うruntime基準値（2026-12-11、Draft）

- Codegenの元JDK11・実CLIで固定API定義を5新規JVMから処理。各26ファイル・224,208 bytesは元goldとrawで一致し、処理全体の中央値1.291秒（範囲1.102〜1.526秒）。生成物・製品依存は変更しない。
- Validatorの元JDK17・公開APIに対し、実行前に固定した11語彙/58schema/243独立ケースを全件使用。123 valid/120 invalidと全返却messageを照合・消費。5新規JVM単位のparse/validate/照合は中央値約80.6万calls/s（約74.7〜85.2万）。schema再利用・起動除外・固定warmup・共有ホスト等の境界を記録。
- 反復呼出数を独立試験数と混同せず、全5試行を保持。Codegen recorderの失敗保存/timeout判定を独立レビューで修正、実行時runnerと測定値は維持し、5異常系を別に確認。配布CLIのコード/依存は変更しない。
- [再現手順・全結果・独立レビュー](evals/full-products/20261211/runtime/README.md)。空処理の旧性能試験と既存1,451期待値不一致は別の既知結果として保持。未完了のOS/ホスト/配布受入は[Issue #32](https://github.com/automationjp/agentic-plugins/issues/32)で追跡。

## P2 実案件向け条件付きドメイン知識（2026-12-11、Draft）

- 十進数、非同期取消、JDBC、Jackson 2.x、JUnit/JMHの5補助資料を追加し、SKILL.mdから対象別に参照する。一次仕様と固定版の成熟実装を比較し、採用の強制・未確認技術への誤適用を避ける。
- 実案件パイロット用の追加12シナリオ・記録票を固定。独立JDKプローブ23検査を3新規JVMで実行、69/69成功（OpenJDK21、Java17 target）。実ライブラリ・ホスト評価は未実施。
- 正本Ontology v0.6.0（188ルール/88出典）・版・履歴・既存CLIを維持。補助資料の実装例は調査であり、ライブラリ追加・全製品実行・公開配布ではない。

## 製品全体・Maven宣言・最終JAR受入（2026-12-11、Draft）

- 元ソースを変更せず3製品の通常ライフサイクルを完走。Validator/JDK17は7,111成功・325既存skip、Codegen/元CI JDK11は26成功・Invoker2/2・5reactor、PetClinic/追加JDK21・target17は79成功・既存4skip。PetClinicのMockito起動失敗50件と公式起動時agent設定後の同一83件の結果を分けて保存。
- 実POMで見落としたmaven-compiler-pluginのproperty経由targetをJDK標準StAXで観測。名前空間/CDATA/DTD外部資源拒否/有限入力、source/targetとreleaseの形式差を検証。独立レビュー指摘を修正しContext検査67件。標準java.xmlを使用、外部ライブラリ追加なし。
- 最終配布同一JARでJDK17/21/25各435検査・追加知識50・旧契約23・Adapter112、3版の同梱起動が成功。63 Java原本/試験のSHA一致、固定52ラベルも最終JARで52/52一致。
- Validator既存性能試験は成功表示でも実処理0回と判明。独立非空診断で拒否し、runtime性能は未評価。計測対象の非空確認と既存instrumentationの保持を条件付き補助知識へ追記。
- 原本・実行ログ・失敗経緯・固定版は[製品全体の記録](evals/full-products/20261211/README.md)。Ontology v0.6.0・188ルールと固定ラベルは維持。CI matrix、PetClinic検出200件上限、OS/3ホスト/正式配布の未受入を明示。

## 実CLI・3版JDK・配布JARの受入（2026-12-11、Draft）

- 未使用2製品の固定52ラベルを、原本65参照JSONと実JARの5 subprocessで再評価し52/52一致。入力・JAR・出力のハッシュ、終了0/1/2と異常系証跡を保存。既存ラベルとOntology v0.6.0は変更しない。
- 通常ビルドで削除済みJavaソースのclassがJARへ残る問題を再現・修正。所有する生成物のみ清掃し、コンパイル失敗時も古いJARを残さない。
- 配布組立で事前生成JARを使用する経路を撤去。ステージ済みソースと同梱JDK17から配布JARを生成し、同じJARに対して同梱17/21/25の全回帰を実行、JARのSHA-256をprovenanceへ記録。
- 固定SHA-256に一致するLinux x64用3完全JDKと対応ソースを取得。PowerShell 7.7.1で実組立、各JDKで401検査・追加知識50・旧契約23・Adapter112状態が成功。システムJavaをPATHから外した同梱3版の起動も成功。ライセンス承認はfalse、公開していない。
- 最新mainを取り込み、ホスト別パッケージとJavaランタイム必須ゲートの競合を解消。実際に梱包する範囲を判定し、通常スキル単体は作成可能、Java必須JDKを欠く配布物は引き続き拒否。共通構造・配布・拒否系54試験が成功。
- [受入監査と残作業](../../docs/research/20261211-java-skill-acceptance.md)。表示版0.1.0 Draft・正本0.6.0を維持。OS/ホスト受入と正式な配布条件の確認は別条件。

## P1 未使用製品の評価・P2補助知識（2026-12-11、Draft）

- JSON Schema ValidatorとAPI Design Codegenの固定6原本Javaファイルを実コンパイル。8821検査中7370一致、1451不一致。代表負例・未確定のnull契約とログを保存。2製品は未変更。
- 事前固定52ラベル（44確定、8未知）を実Java三値判定器と対象26述語/11モジュール活性条件の投影で評価し52一致。全CLI・全原本再受入、独立第二レビューではない。
- 入力全体の検証、元フィールドと正規化値の独立確認、日時・formatの適用条件、公開初期化・等価性の補助資料を既存ルールから条件付き参照可能にする。正本v0.6.0・ルールID/指紋/出典台帳は変更しない。


## Ontology 0.6.0 — P1実部品検証からのP2改版（Draft）

- 固定revisionの独立2製品4 Javaソースを実コンパイルし2730検査・6観測を取得。製品の修正は実施しない。
- 適用条件の評価器と40手動ラベルを追加。6 factを新設、既存5ルールの条件等を改版、TYPE-05/IO-04と一次資料5件を追加。既存186 IDは維持。51モジュール188ルール88資料31技術。本文履歴は5変更・2追加。
- 同一40ラベルの再評価は31/40から40/40へ改善。Contextの精緻化も含む開発事例であり独立holdoutではない。
- OpenJDK 21 / Java17互換: 16スイート401検査、追加実知識50検査、旧23ケース、Adapter112状態、10 metaschema・59 instance成功。完全製品ビルド・同梱JDK/全OS・3ホスト・共通リポジトリ受入は未完了。


## P1 依存座標の版帰属（2026-12-10、Draft）

- Gradle lockfileのgroup/artifactを個別Technology Adapterの厳密なパターンで判定。Boot・Spring Framework・Spring Kafka・Kafka、Hibernate ORMと他familyの版混同を防止。
- 独立製品の実lockfileから抽出した12行の比較で、7 familyの観測版が期待値と一致。実使用状態はunknownを保持。実製品ビルドは未実行。
- 追加9検査、並行Mavenプロパティ修正を含む全16スイート385検査、旧契約23ケース、実知識カタログ受入成功。

## CLI出力のUTF-8保証（2026-12-10、Draft）

- コンソールロケールにかかわらず正常・エラーJSONをUTF-8で出力。ASCII PrintStreamで日本語・補助文字の4検査、LC_ALL=Cの実JARで原本の日本語と一致することを確認。
- 全16スイート366検査、旧契約23ケースを再実行して成功。

## レビュー修正：ビルド・証跡読込（2026-12-10、Draft）

- 空白入りソースパスをNUL区切りと引用済み配列で保持。PowerShellの読み取り専用自動変数 `$HOME` と衝突する `$Home` を `$JdkHome` へ変更。
- 証跡検証に1レポート256 MiBの累積読込予算を追加。予算超過は未検証として失敗し、失敗したハッシュの読込も加算。Java実機の新規14検査成功。
- 空白入りディレクトリのLinux実ビルド、全16スイート362検査、旧契約23ケース、原本全知識JSONの構造・横断検査が成功。PowerShellおよび同梱JDK 17/25は未実行。

## P0 カタログ入力契約の厳格化（2026-12-10、Draft）

- 旧Node版の有限カタログ契約をJava validateに復元。必須/余分なfield、module descriptor drift、ルール規範レベルとscope、根拠資料の形式と日付、技術版・適用状態、6軸スコア・重み・採否を検証する。31変異検査をCliTestに追加。
- 汎用JSON Schema engineや意味的・製品試験を実装したことにはしない。実原本による統合受入は別途実行する。


## P0 旧Nodeカタログ回帰の移植（2026-12-10、Draft）

- 固定旧版22テスト群の期待値をJavaの23ケースへ移植。通常ビルド・同梱JDKの実カタログ受入入口に接続。
- 51モジュール186ルールの選択用データで18ケース成功。全原本JSONでの全23ケース実行は未完了。


## P0 Policy・Profile契約の回復（2026-12-10、Draft）

- 旧Node版と現行Policy schema v2に従い、必須/余分な項目、規範レベル、組織規約出典、検証方法、適用条件を検査する。既存の例外承認・三値論理を維持。
- Profileは表示順だけに適用し、ロードや適用判定は変更しない。Policyの条項・出典と詳細の組織規約スコープを復元。17追加検査を実行。


## P0 CLI subprocess・JSON入力境界（2026-12-10、Draft）

- JSONファイル読み込みを指定バイト数+1で実際に打ち切り、最終要素symlinkの追跡を禁止。サイズ境界、日本語UTF-8、不正UTF-8・欠落・重複JSON等の11検査を追加。
- 比較・証跡CLI回帰をin-processから同一JDKの実subprocessに変更し、終了0/1/2とJSON stdout/stderrを検証。通常・同梱JDK試験入口を同期。


## P0 比較・証跡入力契約の回復（2026-12-10、Draft）

- 旧Node版の比較・証跡の入力検証をJava側に復元。必須/余分な項目、候補種別、根拠、版、パス構文、件数・重複の検証。採用判断と証跡の意味的判断は引き続き自動化しない。
- 旧Nodeの比較17ケース・証跡5テスト群の期待値を含む45検査をJavaに追加し、通常ビルドと全同梱JDKの受入入口へ登録。旧Node実装は復活させない。


## P0 本文履歴の統合受入（2026-12-10、Draft）

- 実Git revisionのARCH-01本文・登録SHA-256を用い、実OntologyValidatorへの統合fixture検査8項目成功。KnowledgeIndexValidator 16項目成功。通常ビルド・同梱JDK回帰に追加。全原本JSON/全CLI/同梱全JDKの実行は未実施。

## P1 Context・適用条件の入力契約（2026-12-10、Draft）

- 未知キー、nullのobject、重複profile/出典ID、矛盾したstatus/version、述語の余分なフィールドを拒否。実版文字列は不明な形式でも保持し、比較はunknown。
- OpenJDK 21でJava 17互換コンパイル。InputContractTest 31項目を含む9 suite計170 assertion成功、選択用データの51/186・112 Adapter状態再実行成功。完全checkoutと全CLI/同梱JDKは未実施。

## P2 ルール本文改版の追跡（2026-12-10、Draft）

- 固定Git revisionの全51モジュール・186本文の内容指紋を生成。版番号のみの更新と実質変更を区別し、ルール本文/出典ID/モジュール活性条件を固定する。
- 版・変更理由・前後SHA-256・廃止・追加を履歴再生し、`validate` に接続。独立Java fixture24項目成功。原本全JSONでの統合実行・旧版本文の遡及分類は未実施。

## P0 ルール詳細・根拠参照の修正（2026-12-10、Draft）

- `rules show` の組織規約出典を `policy_sources` に分離。汎用出典の欠落・重複を拒否し、同一モジュールのリクエスト内重複読込を解消。
- OpenJDK 21.0.12.1 / `--release 17` で新規RuleShowTest 13項目、PolicyConflictTest 23項目、選択用データの全51モジュール/186ルール/112 Adapter状態の再検査が成功。全checkoutと同梱JDKの受入は未実施。

## P0 全知識カタログの実行受入（2026-12-10、Draft）

- 知識横断のselect/show、未ロード保証、各Adapterの4状態、候補の現行実装への誤適用防止をJava回帰へ追加。通常ビルド/同梱JDKの受入が実referencesを指定する。
- 固定Git revisionから抽出・再構成した選択用データをOpenJDK 21で実行し、51モジュール/186ルール/直接参照82出典/112 Adapter状態成功。原本全JSONの実checkout、完全CLI統合・Windows/17/25は未実施。

## P1 Project Policyの適用・例外管理（2026-12-10、Draft）

- 組織規約と汎用ルールの双方の適用条件を現行/候補別に評価。適用外ルールとの誤衝突を防止し、unknownを保持。`conflicts_with` をSchema v2に登録。
- 判断範囲、両ルール、Policy/Ontology版、シナリオに紐づく例外記録を検証。記録は承認者の権限や署名を保証せず、判断ゲートを自動解除しない。
- OpenJDK 21.0.12.1でJava 17ターゲット、PolicyConflictTest 23項目、既存の適用制御31項目成功。完全checkout、同梱全JDK、PowerShell実行は未検証。

## P0 配布契約の誤公開防止（2026-12-10、Draft）

- 共通Git archiveのZIP配布入口に、JavaスキルまたはTemurin lockを含む対象revisionの出力を作成前に拒否するゲートを追加。過去の対象外revisionや通常スキルは影響しない。
- 独立ゲートのNode.js 22実テスト5件成功。共通パッケージ全体のcheckout統合試験は未実施。Javaスキルを含む完全版ZIPの統合と法務・OS別実機受入は引き続き必要。

## P2 ルールID履歴・廃止管理（2026-12-10、Draft）

- v0.3.0/v0.4.0/v0.5.0の固定Git revisionから131 ID維持・55 ID追加を照合し、マニフェストに履歴正本と専用スキーマを登録。
- Java履歴検査に、版の逆行、IDの重複・再利用、無断欠落・追加、廃止理由、置換先の生存確認を追加。廃止・履歴レコードは通常の適用選択から分離。
- 担当OpenJDK 21.0.12.1でJava 17ターゲットの独立した履歴検査21項目成功。完全checkoutの統合、PowerShellと同梱3版、本文変更の個別監査は未実施。

## P1 Context検出拡充（2026-12-10、Draft）

- Maven/Gradleのliteral compiler/target/source、CI/コンテナ/ローカルJDK指定とGradle lockfileの版候補を出典IDで分離。複数版・証跡上限・未確認を明示し、静的検出で有効版・used/candidateを設定しない。
- 既知ファイル種別限定・生成サブツリー除外・探索上限・証跡上限。14項目の独立fixture試験をOpenJDK 21で実行。全製品/ホスト受入や完全checkoutは未実施。

## P1 候補・未確定条件の独立判定（2026-12-10、Draft）

- 現行構成と候補シナリオを別々に評価し、モジュールとルールのAND、OR/NOT、unknownの不足条件を正確に出力。must/must_notの未確認条件は関連変更の確認ゲートに分離。
- 適用ロジック19項目、実ModulePlanner/RuleSelectionServiceのfixture統合12項目をOpenJDK 21で実行。元ソース/変更ソースのGit blob hashを照合。完全checkout、従来全テストは未実施。
- 同梱JDK受入に両追加テストを追加。配布ステージへSKILL.mdと参照資産を同梱、承認をlock SHA-256に結び付ける。実際のアーカイブ・PowerShell組立は未実施。

## Java CLI / SOLID移行（2026-12-10、Draft）

- 旧Node.jsのスキル固有ルール評価・ライブラリ比較・証跡検査を、Java17互換のオフラインCLIへ完全移行。共通リポジトリ構造バリデータは対象外。
- `CliApplication`はルーティングのみ、`CliComposition`が唯一のcomposition root。`KnowledgeRepository`、`JsonInput`、`RuleConditionEvaluator`、`VersionComparator`、`EvidenceFileIntegrity`等の小さなportに分割。
- 機能: validate, modules plan, rules select/show, library compare, evidence-verify, context detect。三値論理・unknownの理由・candidateの評価用分離・Policy v2の参照/競合管理を維持。
- コンパイル`--release 17`、実測担当JDK21.0.12.1、CLIテスト20件・SOLIDテスト24件成功、Java classfile major61、java.base以外のライブラリ不要。
- Eclipse Temurin 17/21/25公式アーカイブをOS/CPU別に固定し、15 JDKのSHA-256、ソース3件、完全オフライン組立計画とライセンス承認ゲートを追加。アーカイブ/配布実機・法務受入は未実施。
- 旧Java巨大クラスとスキル固有Node.jsスクリプト・テストを削除。監査履歴はアーカイブへ保管。

## Ontology 0.5.0（2026-12-10、Draft）

- 22技術アダプター・55ルール・30資料追加。全51モジュール・186ルール・83根拠・31技術。
- 技術別遅延読込、データ/出典の追跡、JDK compiler/target/runtimeの独立評価。

## Ontology 0.4.0（2026-12-10、breaking）

- 旧Schema v1の互換性廃止、Core/Java/Capability/Adapter/JDK/Experimentalへ分離。
- AND/OR/NOT、版比較、三値論理、根拠付きProject Policy v2へ移行。
