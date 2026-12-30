# Developer Tools Research Workbench

**映像レンダリング・知識検索・環境操作・容量管理・物語構成は別々の用途。**

[English](README.md) · [固定SHA付き5件](docs/CATALOG.md) · [隔離検証ガイド](docs/QA.md) · [権限と安全性](docs/SECURITY.md)

上流5件を固定コミット・最新安定リリース、実行環境、ライセンス、リスクで集約。5件を一体化するものではありません。UI・モーション品質やAnti-Slopへの追加候補は**RAEAの描画評価だけ**。UI Motion Quality Workbench（別途計画中）の実画面レビューと組み合わせて検証候補にできますが、置換・変更はしていません。残りは各分野に分離します。

| 用途 | ツール | 検証する内容 |
|---|---|---|
| 映像・描画 | RAEA | 独立シーンの正しいフレーム出力と負荷 |
| 知識・RAG | RAGFlow | 合成文書から根拠つき検索、情報漏洩防止 |
| 遠隔操作 | Motty | 使い捨て検証端末で権限・接続先境界が保たれるか |
| ストレージ | MangoDisk | 合成ファイルの分析・削除提案の正確さ、範囲外保護 |
| 物語構成 | Pagekin | 合成文章で人物・時系列整合性、モデル通信範囲 |

```mermaid
flowchart LR
 A[目的を一つ選ぶ] --> B[固定SHAと権利確認]
 B --> C[隔離・合成入力]
 C --> D[品質とデータ境界の実測]
 D --> E[人が導入判断]
```

Python 3.11以上・標準ライブラリのみの読み取り専用CLIです。

```sh
python3 workbench.py validate
python3 workbench.py sources
python3 workbench.py list --category creative
python3 workbench.py plan raea
python3 workbench.py plan ragflow
python3 workbench.py plan motty
python3 workbench.py plan mangodisk
python3 workbench.py plan pagekin
python3 -m unittest discover -s tests -v
```

上流のコード・作品は同梱、インストール、実行していません。SSH・クラウド・認証、既存ディスク走査・削除、原稿送信、描画、音楽生成も未実施。計画は実行権限ではありません。RAEAのFSL-1.1-ALv2は競合利用制限があり、単純なOSS扱いは不可。本MITは独自コード・文書だけに適用します。
