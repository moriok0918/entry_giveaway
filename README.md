# entry_giveaway

日本在住の人が「今日応募できる」懸賞を、公式情報で検証して一覧化する Muse skill と、その一覧を公開する GitHub Pages サイトです。

## 一覧を見る

GitHub Pages を有効化すると、次のURLで一覧を閲覧できます。

https://moriok0918.github.io/entry_giveaway/

一覧は `docs/data/giveaways.json` を読み込んで表示します。締切が近い順への並び替え、応募方法やジャンルでの絞り込み、キーワード検索ができます。期限切れの案件は自動で隠れます。

## 構成

- `SKILL.md` と `skill.yaml` は skill 本体です
- `references/discovery.md` は探索と検証の方法です
- `references/data-schema.md` はデータ形式の定義です
- `docs/index.html` は GitHub Pages 用の一覧ページです
- `docs/data/giveaways.json` は検証済み案件のデータで、一覧の正本です
- `scripts/validate_data.py` はデータ形式の検証スクリプトです
- `templates/ledger.md` は応募済み台帳の雛形です。台帳そのものは個人の記録を含むため、このリポジトリには置きません

## GitHub Pages の有効化

1. リポジトリの Settings を開く
2. Pages を開く
3. Build and deployment の Source で「Deploy from a branch」を選ぶ
4. Branch で `main` と `/docs` を選んで保存する

## データの更新

skill を使って探索と検証を行い、`docs/data/giveaways.json` を更新して push すると、一覧に反映されます。更新前に検証スクリプトを実行してください。

```bash
python3 scripts/validate_data.py
```

## 注意

- 一覧に載せるのは主催者が公開しているキャンペーン情報だけです。個人情報や応募済みの記録は含みません
- 応募条件は変わることがあります。応募前に必ず公式ページで最新情報を確認してください
