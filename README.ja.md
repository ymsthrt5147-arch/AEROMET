# AEROMET — 航空気象学習ラボ

航空気象の原理・複合現象を、操作できる図、模式的な3D表現、段階的な解説、架空の気象資料で学ぶブラウザベースの教育プロジェクトです。航空従事者・訓練生・教官を主な想定利用者としています。

**教育専用です。実運航の飛行計画、飛行可否・運航判断、気象予報には使えません。** 架空資料は空港名や時刻にかかわらず実際の実況ではありません。

**公開版：0.76-oss.2** ／ メンテナー：[ymsthrt5147-arch](https://github.com/ymsthrt5147-arch)

[検証状況](https://github.com/ymsthrt5147-arch/AEROMET/actions/workflows/ci.yml) · [English](README.md) · [保守方針](docs/MAINTENANCE.md)

[ブラウザで使う](https://ymsthrt5147-arch.github.io/AEROMET/) · [リリース一覧](https://github.com/ymsthrt5147-arch/AEROMET/releases) · [検証記録](docs/VERIFICATION.md)

## 学習できる内容

- 4段階・46科目の日本語カリキュラム（基礎原理、航空気象、複合現象、統合読解）
- 空気塊、安定度、風、前線、積乱雲、山岳波、放射冷却、海陸風、浮力、高層図、低気圧の11独立実験
- 模式3D・ベクトル図、解説の段階再生、理解度確認、復習機能
- 架空の気象資料を使用した鉛直・水平・経路断面の読解演習
- ブラウザが対応する場合の音声読み上げとローカル学習進捗保存

`index.html` をブラウザで開くか、フォルダで `python -m http.server 8000` を実行し `http://localhost:8000/` を開きます。学習機能に外部APIやアカウントは不要です。最初に講座と実験を表示し、「架空の気象サンプル」で資料読解の演習を開きます。実気象取得、ローカルAI、自動更新の操作は表示せず、ネットワークによる資料取得も遮断しています。

## OSSとしての目的

気象現象の名称や観測値だけでなく、その成因と複数の根拠の関係を理解するための教材を、学習者・教官・開発者が検証・改善できる形で提供することを目指します。広範な外部利用実績や独立した内容監査は未確立です。学習内容の改善、誤りの指摘、アクセシビリティ改善、テスト追加を歓迎します。

## 開発・保守

[貢献方法](CONTRIBUTING.md) · [変更履歴](CHANGELOG.md) · [ロードマップ](docs/ROADMAP.md) · [モデルの限界](docs/MODEL_LIMITATIONS.md) · [参考資料](docs/REFERENCES.md)

`python tests/check_source.py` で静的検査（Node.js 22以上）、`python -m pip install -r tests/requirements.txt`、`python -m playwright install chromium`、`python tests/smoke.py` でブラウザ検査を行います。

[検証記録](docs/VERIFICATION.md)には、成功したCI実行と対象コミット、公開デモで確認した操作、未検証の範囲を記載しています。

本プロジェクト独自のコード・解説・模式図を[MITライセンス](LICENSE)で提供します。リンク先の外部資料には各提供元の規約が適用されます。新規公開のリポジトリであり、外部利用者数や長期の公開保守実績を主張するものではありません。
