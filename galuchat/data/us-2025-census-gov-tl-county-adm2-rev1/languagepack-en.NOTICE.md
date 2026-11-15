# us-2025-census-gov-tl-county-adm2-languagepack-en NOTICE

本パッケージは、`us-2025-census-gov-tl-county-adm2-rev1.zip`内の`tl_2025_us_county.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、基準の表記からASCII表示へ加工したGaluchatの成果物である。

## 原典と利用条件

以下は、基準リリースの出典・版・利用条件・帰属表示を引き継いだ記録である。
既存の加工表示は上流での加工履歴を示し、本言語パックで追加した加工は次節に記載する。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

### U.S. Census Bureau 2025 TIGER/Line County and Equivalent Entities

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | TIGER/Line Shapefile, Current, Nation, U.S., County and Equivalent Entities（`tl_2025_us_county`） |
| 入力バージョン・基準時点 | 2025年版。境界・名称は2025-01-01時点、公開日は2025-09-23。 |
| 提供者・権利者 | U.S. Department of Commerce, U.S. Census Bureau, Geography Division |
| 取得日 | 未記録 |
| 取得元 | [2025 TIGER/Line Shapefiles配布ページ](https://www.census.gov/geographies/mapping-files/2025/geo/tiger-line-file.html)、[原典ZIP](https://www2.census.gov/geo/tiger/TIGER2025/COUNTY/tl_2025_us_county.zip) |
| ライセンス・利用条件 | [2025 TIGER/Line技術文書 第1章](https://www2.census.gov/geo/pdfs/maps-data/data/tiger/tgrshp2025/TGRSHP2025_TechDoc_Ch1.pdf)および原典ZIP内の`tl_2025_us_county.shp.iso.xml`。米国政府著作物の著作権保護は17 U.S.C. §105により適用されない。 |
| 再配布条件 | 原典ZIP内のISO metadataは、製品・出版物への利用時にU.S. Census Bureauを出典として明示するよう求める。技術文書は`TIGER/Line®`の商標使用と、原典を再梱包して配布する場合の表示について注意を定める。本リリースは原典ZIPを同梱しない。 |

> Source: U.S. Census Bureau, 2025 TIGER/Line® Shapefiles, County and Equivalent Entities.
>
> Derived and processed by the Galuchat project. This product is not endorsed by the U.S. Census Bureau.

## 本言語パックでの加工

基準辞書に収録された原典の英語表示名を採用し、固定した文字対応表でASCII表示へ変換した。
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

> # us-2025-census-gov-tl-county-adm2 NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | U.S. Census Bureau 2025 TIGER/Line County（50州・District of Columbia） |
> | リリースパッケージID | `us-2025-census-gov-tl-county-adm2` |
> | リリース版・基準時点 | 2025年版、境界・名称の基準日2025-01-01 |
>
> このリリースパッケージは、米国国勢調査局の2025年版TIGER/Line® ShapefileをGaluchat用に加工したものである。米国国勢調査局が本加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### U.S. Census Bureau 2025 TIGER/Line County and Equivalent Entities
>
> このグループは、同一の原典、利用条件および出典表示が適用される成果物をまとめる。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `tl_2025_us_county_WGS84-grid-512-100.wgsmapset.glc`, `tl_2025_us_county_WGS84-grid-8192-1000.wgsmapset.glc`, `tl_2025_us_county_WGS84-grid-16384-10000.wgsmapset.glc`, `tl_2025_us_county.giswordbook`, `tl_2025_us_county.utf16.giswordbook`, `tl_2025_us_county.names.csv`, `data-spec.md` |
> | 入力データまたは上流成果物 | TIGER/Line Shapefile, Current, Nation, U.S., County and Equivalent Entities（`tl_2025_us_county`） |
> | 入力バージョン・基準時点 | 2025年版。境界・名称は2025-01-01時点、公開日は2025-09-23。 |
> | 提供者・権利者 | U.S. Department of Commerce, U.S. Census Bureau, Geography Division |
> | 取得日 | 未記録 |
> | 取得元 | [2025 TIGER/Line Shapefiles配布ページ](https://www.census.gov/geographies/mapping-files/2025/geo/tiger-line-file.html)、[原典ZIP](https://www2.census.gov/geo/tiger/TIGER2025/COUNTY/tl_2025_us_county.zip) |
> | ライセンス・利用条件 | [2025 TIGER/Line技術文書 第1章](https://www2.census.gov/geo/pdfs/maps-data/data/tiger/tgrshp2025/TGRSHP2025_TechDoc_Ch1.pdf)および原典ZIP内の`tl_2025_us_county.shp.iso.xml`。米国政府著作物の著作権保護は17 U.S.C. §105により適用されない。 |
> | 再配布条件 | 原典ZIP内のISO metadataは、製品・出版物への利用時にU.S. Census Bureauを出典として明示するよう求める。技術文書は`TIGER/Line®`の商標使用と、原典を再梱包して配布する場合の表示について注意を定める。本リリースは原典ZIPを同梱しない。 |
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、原典の出典を明示し、本リリースがGaluchatによる加工物であることを維持すること。
>
> > Source: U.S. Census Bureau, 2025 TIGER/Line® Shapefiles, County and Equivalent Entities.
> >
> > Derived and processed by the Galuchat project. This product is not endorsed by the U.S. Census Bureau.
>
> 原典のISO metadataは出典の明示を求め、[技術文書 第1章](https://www2.census.gov/geo/pdfs/maps-data/data/tiger/tgrshp2025/TGRSHP2025_TechDoc_Ch1.pdf)はCensus Bureauの引用を求めている。上の文言は、それらを満たすための本リリースの表示であり、提供元が指定した定型引用文をそのまま転載したものではない。`TIGER/Line®`は出典製品を説明する名称としてのみ使用し、Galuchat製品の独自名称や公認表示として使用しない。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 原典Shapefile ZIPとその付属XMLは本リリースへ収録しない。出典・利用条件・商標に関する表示は`NOTICE.md`に記載する。 |
>
> #### 加工内容
>
> * 原典の3,235区域から50州とDistrict of Columbiaに属する3,144区域を採用し、Puerto Ricoと4つのIsland Areasに属する区域を除外した。
> * NAD83の境界を地域別の座標操作でWGS 84へ変換した。
> * 境界をサンプリングしてGisWordBookコードへ対応付けた区域図と名称辞書を作成した。別の海岸線・水域マスクによるクリップは行っていない。
>
> ## 利用条件と注意
>
> 各成果物には、上記の出典表示と商標に関する注意が適用される。原典の利用条件を確認し、必須の出典表示および加工表示を維持すること。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> Census BureauはTIGER/Line Shapefilesの位置精度・属性精度を保証しない。境界の表現は統計データの収集・集計用であり、管轄権、所有権、法的な土地記述を確定するものではない。本加工物も正確性、完全性、最新性または特定目的への適合性を保証しない。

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
