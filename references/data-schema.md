# データ形式

`docs/data/giveaways.json` が正本である。GitHub Pages の一覧ページはこのファイルを読み込む。

## トップレベル

- `updated_at` は最終更新日時。ISO 8601形式で、タイムゾーンは +09:00 とする。

- `timezone` は `Asia/Tokyo` 固定とする。

- `giveaways` は案件の配列とする。

## 案件の項目

- `id` は主催者とキャンペーンを表す英小文字とハイフンの識別子。URLや締切が変わっても同じキャンペーンなら同じ id を使う。

- `title` は公式ページにあるキャンペーン名。

- `organizer` は主催者名。

- `prize` は賞品の説明。

- `winners` は当選人数。組数で発表される場合は組数を数として入れ、単位は `winners_unit` に書く。公式に書かれていない場合は null とする。

- `winners_unit` は「名」や「組」などの単位。

- `start_date` は応募開始日。`YYYY-MM-DD` 形式。公式に開始日が書かれていない場合は null とする。

- `deadline` は応募締切日時。ISO 8601形式で、タイムゾーンは +09:00 とする。

- `method` は web、sns、line、app、closed、postcard のいずれか。複合する場合は主な方法を1つ選び、詳細は `method_detail` に書く。

- `method_detail` は応募手順の短い説明。

- `purchase_required` は購入やレシートが必要な場合に true とする。

- `genre` は食品、飲料、コスメ、家電、金券、エンタメ、その他から選ぶ。

- `eligibility` は応募資格の要約。日本国内在住であることを含める。

- `announcement` は当選発表の方法と時期の要約。公式に書かれていない場合は null とする。

- `official_url` は主催者の公式ページのURL。

- `verified_at` は公式ページで確認した日。`YYYY-MM-DD` 形式とする。

## 書いてはいけないもの

- 応募者個人の氏名、住所、メールアドレス、電話番号、アカウントの認証情報。

- 応募済みかどうか、当選したかどうかなどの個人の記録。
