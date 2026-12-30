# Pinned source catalog / 固定上流5件

Reviewed 2026-12-30T15:33:40+00:00 · metadata-source-only

## shinyobjectz/raea

TypeScript/Solid/Three.js rendering, videos, interactive 3D; local GPU-oriented.
TypeScript/Solid/Three.jsによる映像・3D制作、ローカルGPU志向。

- Review README: [c8416871e79e1aaaba70630167236d2fcb491947](https://github.com/shinyobjectz/raea/blob/c8416871e79e1aaaba70630167236d2fcb491947/README.md)
- Stable release: [v0.3.0](https://github.com/shinyobjectz/raea/releases/tag/v0.3.0) · `3c00501d20cc837138acc47da160e276f2f65a61`
- GitHub SPDX: NOASSERTION
- Runtime: README Apple Silicon macOS, Linux x86_64, Windows 10/11; source Bun and FFmpeg; v0.3.0 is not compatible with older 0.2 projects.
- 要件: READMEはApple Silicon Mac、Linux x86_64、Windows 10/11。ソースはBun・FFmpeg。0.3は旧0.2作品非互換。
- License review: GitHub NOASSERTION; pinned LICENSE FSL-1.1-ALv2, competing-use restriction and delayed Apache-2.0 conversion per version. Not a permissive open-source license at current revision.
- 権利: GitHub NOASSERTION。固定LICENSEはFSL-1.1-ALv2、競合利用制限と各版の将来Apache-2.0移行。現時点で単純なOSS扱い不可。
- Risk: MCP can execute local rendering; approve file/GPU budgets, assets and external media rights. Cloud service optional; never import existing projects into 0.3 without a copy. Do not vendor into competing product before legal review.
- 注意: MCP・GPU負荷・入力素材の権利・出力範囲確認。クラウド任意。旧作品上書き禁止。競合製品に組込不可否を権利審査。
- Supplementary: [pinned LICENSE](https://github.com/shinyobjectz/raea/blob/c8416871e79e1aaaba70630167236d2fcb491947/LICENSE)

## infiniflow/ragflow

RAG and agent-context infrastructure with document ingestion and retrieval.
文書取り込み・検索・RAGを行うエージェント向け知識基盤。

- Review README: [74473e9631c37846ea3b9236a988f1abd47eb3e6](https://github.com/infiniflow/ragflow/blob/74473e9631c37846ea3b9236a988f1abd47eb3e6/README.md)
- Stable release: [v1.1.0](https://github.com/infiniflow/ragflow/releases/tag/v1.1.0) · `43ee1ef65c11b15f6979c7a487fed7cc47a3da98`
- GitHub SPDX: Apache-2.0
- Runtime: README Docker >=24, Compose >=2.26.1; initial recommendation 4 CPU/16 GB RAM/50 GB available disk. Source build Go 1.27, Clang/LLD20, CMake >=4 and PCRE2.
- 要件: README Docker 24以上、Compose 2.26.1以上。初期目安4 CPU/16GB RAM/空き50GB。ソースはGo 1.27、Clang/LLD20、CMake4以上、PCRE2。
- License review: GitHub Apache-2.0; model and document/embedding/third-party service terms separate.
- 権利: Apache-2.0表示。モデル・文書・埋込・外部サービス条件は別。
- Risk: Model provider configuration includes LLM, embeddings, reranker, API credentials, and endpoint; local deployment does not imply local inference. Use synthetic docs and separate network/db.
- 注意: LLM/埋込/再ランクにAPIキーと接続先。ローカル設置でも推論がローカルとは限らない。合成文書・ネット/db分離。

## t8y2/motty

SSH/SFTP, port forwarding, remote desktop, assistant and MCP client operations.
SSH/SFTP・転送・リモート画面・AI/MCP操作。

- Review README: [edf0e7fea3cb7f92283ef9060d91d74bd84d4ba9](https://github.com/t8y2/motty/blob/edf0e7fea3cb7f92283ef9060d91d74bd84d4ba9/README.md)
- Stable release: [v0.5.20](https://github.com/t8y2/motty/releases/tag/v0.5.20) · `e5a3dad52d5a0d168521fb7ed84f106cca46dbe4`
- GitHub SPDX: Apache-2.0
- Runtime: README desktop macOS arm64/amd64, Windows amd64/arm64, Linux amd64/arm64; Docker web option. Signing depends on release credentials.
- 要件: README Mac/Windows/Linuxのarm64・x64系、Docker web版。署名はリリース資格情報次第。
- License review: GitHub Apache-2.0; review third-party notices and package signatures separately.
- 権利: Apache-2.0表示。第三者NOTICE、配布署名を別確認。
- Risk: SSH auth, keys/password vault and clipboard, terminals, saved forwards, remote desktops, AI provider, sync and backups are privileged. README says MCP off by default and auth; never assume actual policy holds, no live SSH/login or public listener.
- 注意: SSH鍵・パスワードvault・クリップボード・端末・転送・遠隔画面・AI provider・同期は高権限。READMEのMCP既定OFF/認証は未実測。本番SSH・ログイン・公開待受禁止。

## harry0703/MangoDisk

Disk analysis and cleanup, duplicates, development caches/model management, system maintenance.
容量分析・重複/開発キャッシュやモデルの整理、システム保守。

- Review README: [89534732b08bfbe6a00eb9b6e14a574d2840cd58](https://github.com/harry0703/MangoDisk/blob/89534732b08bfbe6a00eb9b6e14a574d2840cd58/README.md)
- Stable release: [v3.0.3](https://github.com/harry0703/MangoDisk/releases/tag/v3.0.3) · `89534732b08bfbe6a00eb9b6e14a574d2840cd58`
- GitHub SPDX: GPL-3.0
- Runtime: README macOS, Windows, Linux; Tauri/Rust app; v3.0.3 assets include Mac DMG, Win installer/portable, Linux deb/AppImage.
- 要件: README macOS/Windows/Linux、Tauri/Rustアプリ。v3.0.3各配布物あり。
- License review: GitHub GPL-3.0. Review redistribution terms.
- 権利: GPL-3.0表示。再配布条件確認。
- Risk: Deletes, uninstall, startup/system settings can be irreversible. README describes dry-run but no operation performed. Run only on disposable test volume with backups; never scan/delete real user data or models.
- 注意: 削除・アンインストール・起動/システム設定は不可逆の可能性。dry-runはREADME記載だけ。使い捨て検証領域・バックアップ前提、本番データ/モデル走査削除禁止。

## EthanYoQ/Pagekin

Long-form novel planning, character timelines, drafting and review using configured model.
長編小説の構成、人物時系列、執筆・レビューを設定モデルで支援。

- Review README: [66429ea214ca215697ac8e090520dc92e79188fd](https://github.com/EthanYoQ/Pagekin/blob/66429ea214ca215697ac8e090520dc92e79188fd/README.md)
- Stable release: [v1.6.0](https://github.com/EthanYoQ/Pagekin/releases/tag/v1.6.0) · `9a8924dbe404fbef224f190b661de43dfd9027df`
- GitHub SPDX: GPL-3.0
- Runtime: README Windows x64, macOS Apple Silicon/Intel; Linux Ubuntu 24.04 x64 preview. Windows unsigned, macOS ad-hoc only per README.
- 要件: README Windows x64、Mac arm64/Intel、Linux Ubuntu24.04 x64 preview。Windows未署名、Mac ad-hocのみと記載。
- License review: Desktop GPL-3.0; README mentions separate frozen MIT plugin. Manuscript/reference rights and provider terms separate.
- 権利: デスクトップGPL-3.0、READMEでは凍結MITプラグイン別。原稿・参考作品・モデル条件別。
- Risk: Project local storage is not offline inference; writing/review, embeddings/reranker, model calls may send manuscript/settings. WebDAV optional backup uploads. Do not bypass OS trust or use actual manuscripts/keys; synthetic text only.
- 注意: 原稿ローカル保存≠推論オフライン。執筆/校閲・埋込/再ランクで原稿や設定送信、WebDAV backupで外部保存。OS保護回避せず合成文章だけ。
