# Java Implementation — Agent Skill (Draft PR #23)

Java言語・JVMの共通設計原則を基点とし、実際のJDK、フレームワーク、ライブラリ、ミドルウェアが確認されたときにだけ、個別の技術ルールを遅延読み込みする汎用実装スキル。特定Javaバージョン、Spring、Kafka、Maven/Gradle、Pure Javaに固定しません。

**正本**: [SKILL.md](skills/java-implementation/SKILL.md) ・ [技術ドメイン](skills/java-implementation/references/technology-knowledge.md) ・ [モジュール索引](skills/java-implementation/references/module-index.md) ・ [根拠評価](skills/java-implementation/references/source-reviews.json)

現在の知識基線: **51モジュール・188ルール・88資料・31技術（Ontology v0.6.0）**、v2 JSON契約、Project Policy v2、Explicit Experimental opt-in。

追加ドメインの条件付き参照は [SKILL.md の補助知識索引](skills/java-implementation/SKILL.md#条件付き補助知識実装比較時のみ) に集約します。正本の188ルールを増やさず、確認済み技術・変更対象に限って読み込みます。

[開発版の実案件パイロット](evals/domain-pilot/README.md) に、追加知識の12評価シナリオと独立JDKプローブ、記録票を用意しました。正式ホスト評価の既存24シナリオを維持し、起動・非起動・競合の12シナリオを追加しました（36件）。実ホスト受入は未実施です。

[Evidence Delta](skills/java-implementation/references/implementation-deltas/README.md) は一般的なJava解説を増やさず、実装判断を変える版固有の差分を必要時だけ参照する。累計9領域28差分、[固定48シナリオ](evals/implementation-deltas/README.md)。実モデル比較は未実施。

## Java CLI（SOLID参照実装）

スキル固有のCLIはJavaです。旧Node.js実装は撤去しました。責務分離・インターフェース・依存性逆転の詳細は[Java SOLIDアーキテクチャ](skills/java-implementation/java-cli/SOLID_ARCHITECTURE.md)を参照。

開発・検証時には**実際の担当JDK**を明示して同じJDKでコンパイル・単体試験・subprocess試験を実行します。コンパイル対象はJava 17（`javac --release 17`）です。製品側のcompiler / target / runtimeは別情報として扱い、変更しません。

```sh
cd plugins/java-implementation/skills/java-implementation/java-cli
JDK_HOME=/absolute/path/to/developer-jdk bash scripts/build.sh
java -cp build/java-skill.jar jp.automation.javaskill.Cli --knowledge-root ../references validate
java -cp build/java-skill.jar jp.automation.javaskill.Cli --knowledge-root ../references modules plan --context ../assets/context.example.json
java -cp build/java-skill.jar jp.automation.javaskill.Cli --knowledge-root ../references rules select --context ../assets/context.example.json
java -cp build/java-skill.jar jp.automation.javaskill.Cli --knowledge-root ../references context detect --root /path/to/java-project
```

Windowsでは `scripts/build.ps1 -JdkHome C:\path\to\jdk` を利用します。実行にネットワーク、Maven、Gradle、Node.js、Spring等は不要です。通常のJava製品のビルド・試験は、その製品の正規の手順で別途実行します。

**リポジトリ共通のPlugin構造検証のみ**、既存の `node scripts/validate.mjs` をリポジトリルートで実行します。この共通検証器はJava実装の移行対象外です。

## JDK 17 / 21 / 25を同梱する配布計画

配布物は利用者の事前JDKインストールや初回ネットワークを要求しません。公式Eclipse Temurinの完全JDK 17・21・25の各OS/CPU版と、その3版で起動するJava CLIを組み立てます。

- [固定版、OS/CPU、SHA-256、ソースアーカイブ](skills/java-implementation/java-cli/distribution/temurin-artifacts.lock.json)
- [配布設計とライセンスゲート](skills/java-implementation/java-cli/packaging/DISTRIBUTION.md)
- [オフライン起動入口](skills/java-implementation/java-cli/packaging/run-offline.sh)

**過去の固定ソースsnapshotに対するLinux x64の実組立・同梱3版実行記録があります。現行ソースの配布JARは未受入です。** 2026-12-11、固定SHA-256に一致する完全JDKと対応ソースを取得し、PowerShell 7.7.1でステージ済みソースから配布JARを作成しました。同じJARに対する17/21/25の回帰と、システムJavaを利用しない起動が成功しています。legal/以下のファイルとsymlinkを列挙し、必要なソースを同梱しましたが、これは再配布条件の承認ではありません。他OS/CPU、3ホスト、正式な配布審査は未完了です。

## 確認済みと未確認を区別

[現行の受入状態とレビュー対応](../../docs/research/20261211-java-skill-review-followup.md) を参照。歴史的JAR SHA-256と現行ソースの検証状態を別記し、実機合格を新しいrevisionへ持ち越さない。軽微な修正ではCLIを強制せず、必要な版固有知識を選択する。

過去の実行範囲・コマンド・証跡は[2026-12-11受入監査](../../docs/research/20261211-java-skill-acceptance.md)に集約しています。初期移行の履歴は[2026-12-10移行監査](../../docs/research/20261210-java-skill-solid-migration.md)に残しています。

| 受入 | 確認済みの範囲 |
| --- | --- |
| Java CLI（過去snapshot） | Linux x64、同梱Temurin 17.0.21.1+2 / 21.0.13.1+2 / 25.0.5.1+2。各版でJava17向けコンパイル、同一最終配布JARの435検査・追加知識50・旧契約23・Adapter112状態 |
| 知識データ | 原本51モジュール・188ルール・88出典・31技術、参照と本文履歴の整合 |
| 未使用2製品の適用判定 | 全参照JSONと実JARを使用して52/52一致。手動Contextに対する限定評価であり、自動検出や製品全体の品質とは別 |
| 製品全体のビルド | 原本無変更。Validator/JDK17: 7,111成功・325skip、Codegen/元CI JDK11: 26成功・Invoker2/2、PetClinic/追加JDK21・target17: 79成功・既存4skip |
| 限定runtime基準値 | 各5新規JVM。Codegen実生成26ファイルはgoldと一致・中央値1.291秒。Validator243独立ケースのparse/validate/照合は中央値約80.6万calls/s。異なる測定境界であり製品間の比較ではない |
| Context検出 | Maven compiler-pluginと同POMのpropertyを解析、source/target/releaseを区別。3製品でunknown維持。CI matrix式は未確定観測（展開しない）。探索・解析・保持不足を別通知。長行POM・親継承の不足通知、Context全入口178条件成功。固定実Maven module＋親POM/CIの範囲を再走査、全製品再走査未完了。PetClinic旧走査は200証拠上限 |
| リポジトリ | 原本全686ファイルをGit blob SHAで復元した後、最新mainを統合。共通構造・配布・拒否系54試験 |

**PR #23は必須受入が残るためDraftです。** 現行HEADの再組立・全回帰、他OS/CPUと3ホスト（CHATの対応範囲は別途確認）、クリーン環境、Contextの残る適用範囲、ライセンス承認を[Issue #32](https://github.com/automationjp/agentic-plugins/issues/32)で追跡します。[製品全体・最終JARの証跡](evals/full-products/20261211/README.md)と[限定runtime基準値](evals/full-products/20261211/runtime/README.md)には全試行、元のskip、測定範囲と限界を記録しています。

固定Contextの全CLI受入は、通常ビルド後に次の入口で再実行できます。結果が一致すると0、不一致は1、入力や実行に不備があると2です。

```sh
JDK_HOME=/absolute/path/to/jdk bash plugins/java-implementation/evals/holdout-v0.6.0/run-cli-acceptance.sh /new/result-directory
```

詳細と固定オラクルは[未使用製品の受入](evals/holdout-v0.6.0/README.md)を参照してください。

### P1実部品評価・P2知識改版

独立2製品から固定revisionの4 Javaソースを取り出してコンパイルし2730検査に成功。40個の適用ラベルの評価をもとに6 fact・5既存ルール・2新規ルール・5一次資料を追加した。詳細は[実部品プローブと選択評価](evals/product-probes/README.md)。同一事例での再評価であり、未知製品への汎化や製品全体の品質を保証しない。

### P0 最新配布の原本照合

現行のassemblerはステージ原本と試験JARのSHA-256を記録する。独立した固定Git原本との照合は `node scripts/release-runtime-gate.mjs verify-java-source /path/to/repository <full-commit> /path/to/staged-bundle` で行う。合成Git repoを用いた16試験成功（固定Git objectへの置換refの影響を除外）。実配布物の再受入は未完了であり、この結果は法務承認・3JDK実行を代替しない。

### 通常開発ビルドの試験対象JAR

build.sh / build.ps1を候補JAR生成→同JARでテストコンパイル・全既存suite起動→成功時のみ確定、の順序に統一。Bashは実JDK21のビルド入口fixtureで旧版のclasses実行を再現し、成功3回の各16入口と最終JARのSHA-256一致、旧class除去、試験/コンパイル失敗時の出力扱いを確認。PowerShellは未実行。実製品全CLIの回帰とは別の検証。
