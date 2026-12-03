# 今日応募できる懸賞リスト

## 目的をそろえる

- 日本国内に住み、賞品の送付先が日本国内の人が応募できる懸賞だけを扱う。

- 「今日応募できる」を、応募開始日が今日以前で、応募締切が今日の終わり以降のものと定義する。日付はすべて Asia/Tokyo で判定する。

- 個人情報、応募済みの記録、当選の記録はこのリポジトリに書かない。一覧に載せるのは主催者が公開しているキャンペーン情報だけにする。

## 探索する

- 探索の詳しい手順は [references/discovery.md](references/discovery.md) を読み、その手順に従う。

- 懸賞まとめサイトとSNS検索で候補を広く集め、候補ごとに主催者の公式ページを開いて裏取りする。

- 公式ページで確認できない項目は推測で埋めず、null または「未確認」と記録する。

- 検索結果の抜粋だけで一覧に載せない。最低でも公式ページの本文で応募期間と応募資格を確認する。

## 検証して絞る

- 次の5点を公式ページで確認できた候補だけを一覧に残す。
  - 応募資格が日本国内在住で、賞品の発送先が日本国内であること
  - 応募期間と締切日時
  - 賞品と当選人数。当選人数が公式に書かれていない場合は null にする
  - 応募方法の種類。web、sns、line、app、closed、postcard のいずれかに分類する
  - 当選発表の方法と時期。書かれていない場合は null にする

- 締切を過ぎたもの、海外発送のみのもの、資格条件を満たさないものは除外し、除外理由を作業メモに残す。

- SNSアカウントは、主催者の公式サイトからリンクされている場合だけ公式とみなす。なりすましが疑われる候補は除外する。

- 公式URLと「主催者とキャンペーン名」の組み合わせで重複を取り除く。

## データを更新する

- データの形式は [references/data-schema.md](references/data-schema.md) に従い、`docs/data/giveaways.json` を更新する。これが GitHub Pages が読み込む正本である。

- 1件ごとに id、タイトル、主催者、賞品、当選人数、開始日、締切、応募方法、購入の要否、ジャンル、公式URL、検証日時、当選発表を記録する。

- 更新のたびにトップレベルの updated_at を Asia/Tokyo の現在日時に変える。

- 締切を過ぎた案件はデータから削除せず、status を expired にして残すかは運用で決める。初期運用では締切を過ぎた案件は次回更新時に取り除く。

- 更新後に `python3 scripts/validate_data.py` を実行し、形式エラーがないことを確認してからコミットする。

## 応募と当選確認の扱い

- このskillの主機能は探索と一覧化である。実際の応募は、ユーザーが候補ごとに内容を確認して承認した場合だけ行う。

- 応募規約が自動操作や代理応募を禁止しているキャンペーンでは応募を代行せず、手順だけを案内する。

- 当選確認は、応募済み台帳がリポジトリ外で管理されている場合にだけ行う。当選発表の方法がメール、DM、発送をもって発表、発表ページのどれかを台帳に記録し、発表時期に合わせて確認する。

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for このリポジトリへのファイルの push と読み取り。

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [チャンスイット](https://www.chance.com/) for 懸賞の新着と締切間近の候補を拾う。ここで拾った候補は必ず公式ページで裏取りする。

- 主催者の公式キャンペーンページ for 応募資格、応募期間、賞品、応募方法、当選発表の確認。ブラウザで開くときは公式URLをそのまま使う。
