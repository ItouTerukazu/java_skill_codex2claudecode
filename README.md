# java-implementation の相互評価（Codex 回答 → Claude Code 採点）

固定コミット `64d09501f75d0cd734a6e63e6ea9089474416181` のスキルを対象とする。段階1・2は Java に関する質問への回答を評価する。コードを変更する課題は段階4で扱う。[計画書](PLAN.md) · [逆方向のリポジトリ](https://github.com/ItouTerukazu/java_skill_claudecode2codex)

## 現在地

Claude Code に渡す最初の Java 実装は [請求明細の税率別集計](implementation/invoice-totals/TASK.md)。GPT-6.2 Astra（このチャットの設定は xhigh）が実装し、JDK 17 の受入テスト22件に合格した。評価担当は Claude Opus 5.5。審査に使う課題文と提出物は [評価依頼](implementation/invoice-totals/REVIEW.md) から確認できる。

固定48問の比較は別途、段階0で構成、実行計画、Linux 上のスキル発見を検証した。隔離した実モデルで構成Dを起動した証跡の取得が残っている。固定48問の回答・採点は各0件。[準備監査](project_memory/audit/reports/stage0.json)

| 比較条件 | Codex 側の実体 | 検証内容 |
| --- | --- | --- |
| A | 対象スキルを配置しない | Codex の一覧に対象名なし |
| D | 固定ソースから評価者用の `evals/` を除いた全184ファイル | Codex で発見。別のビルド用コピーで Linux / OpenJDK 17 の回帰と CLI の validate が成功 |
| E | D から188ルール・CLI 関連を除いた30ファイル | Codex で発見。D と E の Claude プラグインマニフェストも検証済み |

構成Eの編集箇所とファイル集合、試行用の12問は逆方向の作業コピーと共通。Linux 用の構成は固定コミットの Git blob を使用した。照合時点で逆方向とのバイト差は D の76ファイル、E の1ファイルにあり、いずれも改行のみ。ファイル別 SHA-256 と E で除去・差し替えた原本のハッシュは `arms/*.manifest.json` に記録した。[両方向の照合ログ](project_memory/runlogs/compare-arms.txt)

## 再現手順

Python 3.9 以降、Git、Node.js を用いる。固定ソースのチェックアウトは運用者だけが読む。各比較の実行条件案は `settings/hosts.json` にある。モデル・推論設定を確定したら実行前に計画を生成し直す。

```powershell
git clone --revision=64d09501f75d0cd734a6e63e6ea9089474416181 https://github.com/automationjp/agentic-plugins.git .eval-upstream
python tools/prepare_arms.py .eval-upstream
python tools/prepare_plans.py .eval-upstream
python tools/check_preparation.py .eval-upstream
```

`tools/check_discovery.py` は Linux、Bubblewrap、Node 配布版の Codex CLI と Claude Code の実行ファイルを使う。各 CLI と node を PATH に置き、`python3 tools/check_discovery.py` を実行する。各構成を新しいホームと空の作業ディレクトリで起動し、リポジトリと実ホームをマウントせず、通信をループバックに限定する。Codex の `skills/list` で開示される一覧と Claude Code の `plugin validate` を確認する。この検査はモデルを呼び出さない。検査時の版は Codex CLI 0.154.0、Claude Code 2.1.274。[スキルの読込仕様](https://learn.chatgpt.com/docs/build-skills) · [Codex 非対話実行](https://learn.chatgpt.com/docs/non-interactive-mode) · [Claude Code 非対話実行](https://code.claude.com/docs/en/headless) · [Claude Code のプラグイン](https://code.claude.com/docs/en/plugins/create)

## 実行計画と採点

- `plans/stage*-*.json` は固定評価器の plan 出力。`*.order.json` は各出力の packets に対する0始まりの実行対象インデックスで、元の順序を保持する。実行モデルに渡す入力は当該 packet の prompt 本文のみ。
- 段階1では48件の原本から共通の12件（参照期待8件、参照不要・版不明4件）を選ぶ。A対E、E対Dを各24回答、計48回答実行する。他の36課題を unrun のまま残す。段階2は反復3回の案で各比較288回答。両比較の E はそれぞれ新しいセッションを使う。
- 実モデルのセッションはリポジトリ外の空の作業領域で起動する。Codex は構成ごとの隔離ホームの `.agents/skills` を使用する。Claude Code の採点はスキルを無効化し、回答・required・forbidden・該当する差分本文と共通の採点指示を渡す。認証・推論通信を許可した状態で採点基準の不可視性と外部取得の遮断を確認してから試行を開始する。
- 回答原本は `runs/codex/`、匿名の回答と対応表は `blind/`、採点は `grades/claude-code/`、抜き取りは `human/` にローカル保存する。対応表を採点セッションに渡さない。段階1は両方向を合わせて伊藤さんが15回答を採点する。[採点指示](settings/grading.md)
- 固定評価器の score と audit を比較別に実行する。計画にある中央値と人との一致率は追加集計する。実行記録のない項目は unrun、無効な実行は理由付き invalid とする。
