# AGENTS.md — bearworks-docs

- **`main` に反映すると、Netlifyの自動ビルドで `docs.bearworks.uk` にそのまま公開される。** `main` へのマージやpushは、ユーザーの明示的な承認を得てから行う。
- 記事は `docs/` に置き、`mkdocs.yml` の `nav` に追加する。`nav` にないファイルも、`docs/` に置くだけでWebに公開される。下書きや資料の写しを置かない。
- 変更後は `uv run mkdocs build` を実行し、変更したページにエラーやリンク切れの警告がないことを確認する。
- このリポジトリは公開されている。認証情報、個人情報、非公開リポジトリの内部情報を書かない。
