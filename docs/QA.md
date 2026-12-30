# Isolated evaluation / 用途別安全な検証計画

Do not install all five. Choose one task and compare with the current workflow; no actual software, service or user data is touched by this toolkit. Future trials require explicit scope, a disposable environment and authorization. Use synthetic fixtures instead of user/company files, real credentials, remote hosts or manuscripts. Keep package digest, release SHA, exact host/runtime, expected behavior, measured observations, defects and rollback evidence distinct.

| Candidate | Synthetic fixture | Expected evidence | Stop condition |
|---|---|---|---|
| RAEA | Original simple geometric shape animation, no music, no preexisting project, fixed resolution/frame count | Actual frames, playback, file integrity, elapsed time, GPU/CPU/memory, parity against existing renderer | FSL rights unclear; unexpected network/file access; old project incompatibility; broken frames |
| RAGFlow | Small generated facts/distractors with known answers, private isolated database and test-local endpoint | Recall/precision and citations from known corpus; retrieval and answer provenance; actual traffic and memory/disk footprint | Unauthorized outbound calls, real corpus/keys, unverified vector/LLM/reranker endpoint |
| Motty | Disposable simulated host and synthetic account only, with explicit owner authorization at trial time; no real host details | Host identity checked, denied scopes and permission prompts observed, connection/session boundaries verified | Untrusted host key, external sync, unauthorized tool/remote command, public port exposure |
| MangoDisk | Scratch volume/directory of generated files with known duplicates, preserved outside-scope sentinel | Selected-file receipt, predicted vs known bytes, proposal-only result; after separately approved scratch deletion, outside-scope data unchanged and backup restorable | Scans live data, proposes deletion of non-fixture files, alters settings, asks for elevated real access |
| Pagekin | Newly authored synthetic outline, invented characters and short fictional chronology | Save/reopen/export, consistency and revision history; actual LLM/embedding/rerank egress; no real corpus | Unsigned package trust uncertain, unauthorized provider or backup, real manuscript or protected references |

## RAEA → UI motion evaluation boundary

RAEA is a rendering candidate, not a design rule or proof of anti-slop. Only pair its isolated original render output with the separate UI Motion Quality Workbench's visual QA ideas (actual frames/screens, timing, accessibility, state feedback, motion interruption/reduced-motion and independent review). Do not replace existing GUI, rendering pipeline, or release path based on a README performance claim. Compare one measured clip on the same hardware and conditions. Old projects created with 0.2 are not supported by 0.3 according to upstream README; preserve originals.

## 実践の優先順

1. **目的を選ぶ。** 映像・検索・環境操作・容量分析・執筆支援は同時に使わない。
2. **ライセンスと配布物審査。** レビューしたソースSHAと実際に使うrelease/配布物の一致は別問題。署名、ハッシュ、依存、更新/ネットワークを確認。
3. **隔離・合成入力。** 権限を最初から最小にし、実運用データ・SSH鍵・原稿・実モデル・既存作品を持ち込まない。Dockerも本番通信やホストvolumeを別に隔離する。
4. **データの境界を確認。** ローカルUI≠ローカル推論、ローカル保存≠外部送信なし。ログに秘密が混入しないことも確認。
5. **実測で判定。** エラー、復元、境界逸脱、性能、機能を独立確認。実際の完了・展開・公開は人の承認を必要とする。
