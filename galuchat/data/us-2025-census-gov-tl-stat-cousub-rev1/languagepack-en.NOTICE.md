# us-2025-census-gov-tl-stat-cousub-languagepack-en NOTICE

本パッケージは、`us-2025-census-gov-tl-stat-cousub-rev1.zip`内の`tl_2025_us_cousub.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、基準の表記からASCII表示へ加工したGaluchatの成果物である。

## 原典と利用条件

以下は、基準リリースの出典・版・利用条件・帰属表示を引き継いだ記録である。
既存の加工表示は上流での加工履歴を示し、本言語パックで追加した加工は次節に記載する。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

### U.S. Census Bureau 2025 TIGER/Line ShapefilesおよびLSAD定義

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | County Subdivision State-based Shapefiles（`tl_2025_<STATEFP>_cousub.zip`の56地域）, County and Equivalent Entities（`tl_2025_us_county.zip`）, States and Equivalent Entities（`tl_2025_us_state.zip`）, Legal/Statistical Area Description（LSAD）定義。 |
| 入力バージョン・基準時点 | 2025年版TIGER/Line Shapefiles。境界・名称は2025-01-01時点、公開日は2025-09-23。種別表示は同版原典のLSAD・名称表記に対応する。 |
| 提供者・権利者 | U.S. Department of Commerce, U.S. Census Bureau, Geography Division |
| 取得日 | COUSUB原典ZIP：2026-10-29（取得済みファイルのスタンプを取得日の代用とする）。State・County原典およびLSAD定義の取得日は未記録。 |
| 取得元 | 公式配布ページ：[https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.2025.html](https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.2025.html), COUSUB原典一覧：[https://www2.census.gov/geo/tiger/TIGER2025/COUSUB/](https://www2.census.gov/geo/tiger/TIGER2025/COUSUB/), COUSUB原典ZIP（州コード01）：[https://www2.census.gov/geo/tiger/TIGER2025/COUSUB/tl_2025_01_cousub.zip](https://www2.census.gov/geo/tiger/TIGER2025/COUSUB/tl_2025_01_cousub.zip), County原典：[https://www2.census.gov/geo/tiger/TIGER2025/COUNTY/tl_2025_us_county.zip](https://www2.census.gov/geo/tiger/TIGER2025/COUNTY/tl_2025_us_county.zip), State原典：[https://www2.census.gov/geo/tiger/TIGER2025/STATE/tl_2025_us_state.zip](https://www2.census.gov/geo/tiger/TIGER2025/STATE/tl_2025_us_state.zip), LSAD定義：[https://www.census.gov/library/reference/code-lists/legal-status-codes.html](https://www.census.gov/library/reference/code-lists/legal-status-codes.html) |
| ライセンス・利用条件 | 2025 TIGER/Line技術文書第1章：[https://www2.census.gov/geo/pdfs/maps-data/data/tiger/tgrshp2025/TGRSHP2025_TechDoc_Ch1.pdf](https://www2.census.gov/geo/pdfs/maps-data/data/tiger/tgrshp2025/TGRSHP2025_TechDoc_Ch1.pdf)。米国政府著作物に対する17 U.S.C. §105の説明と、各原典ZIP内のISO metadataの利用条件に従う。 |
| 再配布条件 | 原典は加工物・出版物に利用できるが、ISO metadataはU.S. Census Bureauを出典として明示するよう求める。技術文書はCensus資料の再製・出典表示と、`TIGER/Line®`等の商標および原典の再梱包時の表示に関する注意を定める。原典の取得・加工・再配布について個別申請を要求する記載はない。 |

> Source: U.S. Census Bureau, 2025 TIGER/Line® Shapefiles, County Subdivisions, Counties and Equivalent Entities, States and Equivalent Entities; Legal/Statistical Area Description definitions.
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

> # us-2025-census-gov-tl-stat-cousub NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | U.S. Census Bureau 2025 TIGER/Line County Subdivisions |
> | リリースパッケージID | `us-2025-census-gov-tl-stat-cousub` |
> | リリース版・基準時点 | 2025年版、境界・名称の基準日2025-01-01。 |
>
> このリリースパッケージは、以下に記載する米国国勢調査局の原典をGaluchat用に加工したものである。米国国勢調査局が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### U.S. Census Bureau 2025 TIGER/Line ShapefilesおよびLSAD定義
>
> このグループは、同一の提供者・利用条件・出典表示が適用される原典と、その加工成果物をまとめる。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `data-spec.md`, `NOTICE.md`, `tl_2025_us_cousub_WGS84-grid-512-100.wgsmapset.glc`, `tl_2025_us_cousub_WGS84-grid-8192-1000.wgsmapset.glc`, `tl_2025_us_cousub_WGS84-grid-16384-10000.wgsmapset.glc`, `tl_2025_us_cousub.giswordbook`, `tl_2025_us_cousub.utf16.giswordbook`, `tl_2025_us_cousub.names.csv` |
> | 入力データまたは上流成果物 | County Subdivision State-based Shapefiles（`tl_2025_<STATEFP>_cousub.zip`の56地域）, County and Equivalent Entities（`tl_2025_us_county.zip`）, States and Equivalent Entities（`tl_2025_us_state.zip`）, Legal/Statistical Area Description（LSAD）定義。 |
> | 入力バージョン・基準時点 | 2025年版TIGER/Line Shapefiles。境界・名称は2025-01-01時点、公開日は2025-09-23。種別表示は同版原典のLSAD・名称表記に対応する。 |
> | 提供者・権利者 | U.S. Department of Commerce, U.S. Census Bureau, Geography Division |
> | 取得日 | COUSUB原典ZIP：2026-10-29（取得済みファイルのスタンプを取得日の代用とする）。State・County原典およびLSAD定義の取得日は未記録。 |
> | 取得元 | 公式配布ページ：[https://www.census.gov/<wbr>geographies/<wbr>mapping-files/<wbr>time-series/geo/<wbr>tiger-line-file.<wbr>2025.html](https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.2025.html), COUSUB原典一覧：[https://www2.census.gov/<wbr>geo/tiger/TIGER2025/<wbr>COUSUB/](https://www2.census.gov/geo/tiger/TIGER2025/COUSUB/), COUSUB原典ZIP（州コード01）：[https://www2.census.gov/<wbr>geo/tiger/TIGER2025/<wbr>COUSUB/<wbr>tl_2025_01_cousub.zip](https://www2.census.gov/geo/tiger/TIGER2025/COUSUB/tl_2025_01_cousub.zip), County原典：[https://www2.census.gov/<wbr>geo/tiger/TIGER2025/<wbr>COUNTY/<wbr>tl_2025_us_county.zip](https://www2.census.gov/geo/tiger/TIGER2025/COUNTY/tl_2025_us_county.zip), State原典：[https://www2.census.gov/<wbr>geo/tiger/TIGER2025/<wbr>STATE/<wbr>tl_2025_us_state.zip](https://www2.census.gov/geo/tiger/TIGER2025/STATE/tl_2025_us_state.zip), LSAD定義：[https://www.census.gov/<wbr>library/reference/<wbr>code-lists/<wbr>legal-status-codes.html](https://www.census.gov/library/reference/code-lists/legal-status-codes.html) |
> | ライセンス・利用条件 | 2025 TIGER/Line技術文書第1章：[https://www2.census.gov/<wbr>geo/pdfs/maps-data/<wbr>data/tiger/<wbr>tgrshp2025/<wbr>TGRSHP2025_TechDoc_Ch1.pdf](https://www2.census.gov/geo/pdfs/maps-data/data/tiger/tgrshp2025/TGRSHP2025_TechDoc_Ch1.pdf)。米国政府著作物に対する17 U.S.C. §105の説明と、各原典ZIP内のISO metadataの利用条件に従う。 |
> | 再配布条件 | 原典は加工物・出版物に利用できるが、ISO metadataはU.S. Census Bureauを出典として明示するよう求める。技術文書はCensus資料の再製・出典表示と、`TIGER/Line®`等の商標および原典の再梱包時の表示に関する注意を定める。原典の取得・加工・再配布について個別申請を要求する記載はない。 |
>
> COUSUBの各固定ダウンロードURLは、上記ZIPの`tl_2025_01_cousub.zip`内の`01`を対象の2桁`STATEFP`に置き換えたものである。対象コードは`01`, `02`, `04`, `05`, `06`, `08`, `09`, `10`, `11`, `12`, `13`, `15`, `16`, `17`, `18`, `19`, `20`, `21`, `22`, `23`, `24`, `25`, `26`, `27`, `28`, `29`, `30`, `31`, `32`, `33`, `34`, `35`, `36`, `37`, `38`, `39`, `40`, `41`, `42`, `44`, `45`, `46`, `47`, `48`, `49`, `50`, `51`, `53`, `54`, `55`, `56`, `60`, `66`, `69`, `72`, `78`の56地域である。
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、原典の出典と、Galuchatによる加工物であることを示す次の表示を維持すること。
>
> > Source: U.S. Census Bureau, 2025 TIGER/Line® Shapefiles, County Subdivisions, Counties and Equivalent Entities, States and Equivalent Entities; Legal/Statistical Area Description definitions.
> >
> > Derived and processed by the Galuchat project. This product is not endorsed by the U.S. Census Bureau.
>
> 提供元は必須の定型引用文を指定していない。上記は出典明示の要求と加工物の識別を満たすための本リリースの表示であり、提供元の指定文言を転載したものではない。`TIGER/Line®`は原典製品の説明としてのみ使用し、Galuchat製品の独自名称や公認表示に使用しない。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 原典の利用条件には、加工物への原典ZIP・付属XML・LSAD定義表の同梱を要求する記載はない。本リリースはこれらを同梱せず、出典・利用条件・加工表示を本NOTICEに記載する。 |
>
> #### 加工内容
>
> - 地域別のCOUSUB原典を結合し、同じ2025年版のCounty・Stateにコードで対応付けた名称・種別を付与した。
> - 原典の区域と未定義水域区域を保持し、別の海岸線・水域マスクによる切り抜きは行っていない。
> - 対象地域に応じて測地系変換または公表経緯度の互換扱いを行い、Galuchat用の区域図・辞書・原典ID対応表を作成した。座標の扱いとデータ仕様は`data-spec.md`を参照する。
>
> ## 利用条件と注意
>
> 各成果物には、上記の出典・利用条件が適用される。必須帰属表示および加工表示を維持し、原典の利用条件に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> Census BureauはTIGER/Line Shapefilesの位置精度・属性精度を保証しない。境界は統計資料の収集・集計用であり、管轄権、所有権、法的な土地記述を確定するものではない。本加工物も正確性、完全性、最新性または特定目的への適合性を保証しない。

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
