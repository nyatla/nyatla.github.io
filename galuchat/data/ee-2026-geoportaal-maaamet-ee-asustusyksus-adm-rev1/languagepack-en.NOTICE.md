# ee-2026-geoportaal-maaamet-ee-asustusyksus-adm-languagepack-en NOTICE

本パッケージは、`ee-2026-geoportaal-maaamet-ee-asustusyksus-adm-rev1.zip`内の`estonia_asustusyksus_2026.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、基準の表記からASCII表示へ加工したGaluchatの成果物である。

## 原典と利用条件

以下は、基準リリースの出典・版・利用条件・帰属表示を引き継いだ記録である。
既存の加工表示は上流での加工履歴を示し、本言語パックで追加した加工は次節に記載する。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

### Maa- ja Ruumiamet Haldus- ja asustusjaotus

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | Haldus- ja asustusjaotusの`Asustusüksused SHP`。 |
| 入力バージョン・基準時点 | 2026-09-02。原典ZIP名は`asustusyksus_shp.zip`。 |
| 提供者・権利者 | Maa- ja Ruumiamet（エストニア土地・空間計画庁）。 |
| 取得日 | 未記録。 |
| 取得元 | [公式配布・項目説明ページ](https://geoportaal.maaamet.ee/est/ruumiandmed/haldus-ja-asustusjaotus-p119.html)。同ページの`Asustusüksused SHP`から取得。 |
| ライセンス・利用条件 | 公式配布ページはオープンデータとし、[データサービス利用条件](https://kataster.ee/sites/default/files/documents/2024-03/MTP_andmeteenuste_kasutustingimused.pdf)を案内する。特定のCreative Commonsライセンス名は表示されていない。 |
| 再配布条件 | 公開時にMaa- ja Ruumiametを出典表示し、データの基準日を明記する。原典の利用条件に従う。 |

> Haldus- ja asustusjaotus: Maa- ja Ruumiamet 02.09.2026
>
> Derived and processed by Galuchat; not an official Maa- ja Ruumiamet product.

## 本言語パックでの加工

基準辞書のラテン文字による表示（原典名称および既存の補完表示）を引き継ぎ、固定した文字対応表でASCII表示へ変換した。
コード順・所属・スロット・識別属性・空文字を維持して通常形式GisWordBookを再構成し、
原文と結果の対照表、変換規則を作成した。正式な英語名への翻訳や別区域の名称補完は行っていない。
原典の帰属・利用条件と、上記の既存加工履歴およびこの追加加工表示を再配布時も維持すること。

## 文字変換規則の参考データ

Unicode, Inc., [CLDR 48 Latin-ASCII](https://github.com/unicode-org/cldr/blob/release-48/common/transforms/Latin-ASCII.xml)。
Copyright © 1991-2013 Unicode, Inc. / Copyright © 2004-2025 Unicode, Inc.
本対象に必要な文字対応を選び、発音記号除去の結果を固定表に展開した。
記号の個別判断は製造キットの生成仕様書と固定規則に記録する。
[Unicode License V3](https://github.com/unicode-org/cldr/blob/release-48/LICENSE)（Unicode-3.0）の著作権・許諾表示を[下記](#unicode-license)に全文収録する。
CLDR本体やICU実行環境を利用者へ要求するものではない。

## 注意

原典およびUnicodeの条件はそれぞれの対象に適用され、SDK本体のライセンスで置き換えられない。
本NOTICEは原典の利用条件を置き換えず、新たな許諾や提供元の保証・推奨を示すものではない。

<a id="upstream-notice"></a>

## 対応元の地図パッケージのNOTICE（原文）

以下は対応元の地図パッケージの文書である。成果物一覧や同梱ファイルの記述は、この言語パックではなく、その地図パッケージを指す。

> # ee-2026-geoportaal-maaamet-ee-asustusyksus-adm NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | Maa- ja Ruumiamet Asustusüksused（2026-09-02） |
> | リリースパッケージID | `ee-2026-geoportaal-maaamet-ee-asustusyksus-adm` |
> | リリース版・基準時点 | 2026-09-02の原典SHP。 |
>
> このリリースパッケージは、以下に記載する原典データをGaluchat用に加工したものである。原典の提供者または権利者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### Maa- ja Ruumiamet Haldus- ja asustusjaotus
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `data-spec.md`, `NOTICE.md`, `estonia_asustusyksus_2026-grid-512-100.wgsmapset.glc`, `estonia_asustusyksus_2026-grid-4096-1000.wgsmapset.glc`, `estonia_asustusyksus_2026-grid-8192-10000.wgsmapset.glc`, `estonia_asustusyksus_2026.giswordbook`, `estonia_asustusyksus_2026.utf16.giswordbook`, `estonia_asustusyksus_2026.names.csv` |
> | 入力データまたは上流成果物 | Haldus- ja asustusjaotusの`Asustusüksused SHP`。 |
> | 入力バージョン・基準時点 | 2026-09-02。原典ZIP名は`asustusyksus_shp.zip`。 |
> | 提供者・権利者 | Maa- ja Ruumiamet（エストニア土地・空間計画庁）。 |
> | 取得日 | 未記録。 |
> | 取得元 | [公式配布・項目説明ページ](https://geoportaal.maaamet.ee/est/ruumiandmed/haldus-ja-asustusjaotus-p119.html)。同ページの`Asustusüksused SHP`から取得。 |
> | ライセンス・利用条件 | 公式配布ページはオープンデータとし、[データサービス利用条件](https://kataster.ee/sites/default/files/documents/2024-03/MTP_andmeteenuste_kasutustingimused.pdf)を案内する。特定のCreative Commonsライセンス名は表示されていない。 |
> | 再配布条件 | 公開時にMaa- ja Ruumiametを出典表示し、データの基準日を明記する。原典の利用条件に従う。 |
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、提供元とデータ時点を含む次の表示を維持すること。
>
> > Haldus- ja asustusjaotus: Maa- ja Ruumiamet 02.09.2026
> >
> > Derived and processed by Galuchat; not an official Maa- ja Ruumiamet product.
>
> 前段は公式ページの指定する出典・日付表示の形式に従い、本版の日付を記入したもの。後段は本加工物の説明である。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 確認した条件に、原典ファイルや利用条件全文の同梱指定はない。指定の出典・日付表示は本NOTICEに保持する。 |
>
> #### 加工内容
>
> * 原典の集落区域図形を採用し、同一EHAKコードの複数図形を同一区域として扱った。
> * 原典DBFの名称をCP1257として復号し、名称辞書と対応表をUTF-8等の収録文字コードで表現した。
> * 図形をWGS 84経緯度へ変換し、区域図・名称辞書・原典コード対応表へ加工した。
>
> ## 利用条件と注意
>
> 各成果物には、適用される出典・利用条件グループの条件がすべて適用される。必須帰属表示および加工表示を維持し、原典の利用条件に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> 原典および加工物の正確性、完全性、最新性、特定目的への適合性は保証されない。

<a id="unicode-license"></a>

## Unicodeの著作権・許諾表示（全文）

```text
UNICODE LICENSE V3

COPYRIGHT AND PERMISSION NOTICE

Copyright © 2004-2025 Unicode, Inc.

NOTICE TO USER: Carefully read the following legal agreement. BY
DOWNLOADING, INSTALLING, COPYING OR OTHERWISE USING DATA FILES, AND/OR
SOFTWARE, YOU UNEQUIVOCALLY ACCEPT, AND AGREE TO BE BOUND BY, ALL OF THE
TERMS AND CONDITIONS OF THIS AGREEMENT. IF YOU DO NOT AGREE, DO NOT
DOWNLOAD, INSTALL, COPY, DISTRIBUTE OR USE THE DATA FILES OR SOFTWARE.
Permission is hereby granted, free of charge, to any person obtaining a
copy of data files and any associated documentation (the "Data Files") or
software and any associated documentation (the "Software") to deal in the
Data Files or Software without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, and/or sell
copies of the Data Files or Software, and to permit persons to whom the
Data Files or Software are furnished to do so, provided that either (a)
this copyright and permission notice appear with all copies of the Data
Files or Software, or (b) this copyright and permission notice appear in
associated Documentation.
THE DATA FILES AND SOFTWARE ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY
KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT OF
THIRD PARTY RIGHTS.
IN NO EVENT SHALL THE COPYRIGHT HOLDER OR HOLDERS INCLUDED IN THIS NOTICE
BE LIABLE FOR ANY CLAIM, OR ANY SPECIAL INDIRECT OR CONSEQUENTIAL DAMAGES,
OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION,
ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THE DATA
FILES OR SOFTWARE.
Except as contained in this notice, the name of a copyright holder shall
not be used in advertising or otherwise to promote the sale, use or other
dealings in these Data Files or Software without prior written
authorization of the copyright holder.

SPDX-License-Identifier: Unicode-3.0
```
