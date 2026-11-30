# Geoputer website

GitHub Pagesの`/geoputer/`向け静的サイト。日本語・英語の切替にはGaluchatサイトと共通のMaChMLを使用する。マップセット一覧の検索と件数表示は`mapsets.js`が担当する。

マップセットの仕様一覧はGeoputer本体リポジトリの`doc/mapsets-spec.md`。同リポジトリの`tools/generate_mapset_spec.py`で、構築元一覧と地図の選定記録から生成する。このサイトの一覧は同じデータから作る表示用の写しで、日本のセットは`ja`・`en`両方のタイトルと説明を取り込む。各行のZIPはGeoputer v0.1.0リリースの実ファイルに、地図プレビューはGaluchat GIS SDKの対応する元データにリンクする。

```sh
python3 geoputer/tools/generate_catalog.py /path/to/geoputer/mapsets
```

ファームウェアの書込みは[M5BurnerのGeoputer公開ページ](https://burner.m5stack.com/54NPB2)を主な案内先とする。現行ファームウェアはv0.2.0。手動書込み用BINは[GitHub Release v0.2.0](https://github.com/nyatla/geoputer/releases/tag/v0.2.0)へ案内し、M5Burnerではv0.2.0が審査中と表示する。マップセットZIPは引き続きv0.1.0の配布先を参照する。ファームウェアを更新する際は、サイトのバージョン表記とBINのリンクを`application/Version.h`と配布タグに合わせる。
