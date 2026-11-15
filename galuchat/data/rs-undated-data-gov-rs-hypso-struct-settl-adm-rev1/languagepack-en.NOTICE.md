# rs-undated-data-gov-rs-hypso-struct-settl-adm-languagepack-en NOTICE

本パッケージは`rs-undated-data-gov-rs-hypso-struct-settl-adm-rev1.zip`内の`serbia_hypso_struct_settl.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、Galuchatによる派生加工物である。

## 基準データの出典と利用条件

以下は基準リリースの記録・帰属表示を引き継いだもの。既存の加工表示は上流での加工履歴を表す。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | Хипсометријска структура (висинске зоне) општина и насеља（Hypsometric Structure (Altitudinal Zonality) of Municipalities and Settlements）の集落区域配布物Hypso_Struct_Settl。 |
| 入力バージョン・基準時点 | 2021-06-18公開のHypso_Struct_Settl配布物。行政界の基準日は未確認。 |
| 提供者・権利者 | 配布者はГеоаналитичари（Geoanalitičari）。付属解説による境界の出典はGeoSrbija – Open data of National Data Infrastructure、Republic Geodetic Authority（RGZ）。Geoanalitičariの配布物を採用し、RGZからの直接配布物とは表示しない。 |
| 取得日 | 2026-10-05。取得したZIPのファイルスタンプに基づく（日本時間）。 |
| 取得元 | 公式カタログ：[https://data.gov.rs/sr/datasets/khipsometrijska-struktura-visinske-zone-opshtina-i-naselja/](https://data.gov.rs/sr/datasets/khipsometrijska-struktura-visinske-zone-opshtina-i-naselja/)。固定配布URL：[https://geoanaliticari.github.io/depopulacija/data/Indicator_6/Hypso_Struct_Settl.zip](https://geoanaliticari.github.io/depopulacija/data/Indicator_6/Hypso_Struct_Settl.zip)。 |
| ライセンス・利用条件 | Serbian Open Data License 1.0（SODL）。公式カタログの当該データセットはlicenseに`sodl`を指定する。利用条件：[https://data.gov.rs/sr/terms/](https://data.gov.rs/sr/terms/)。 |
| 再配布条件 | 商用・非商用の複製、加工、結合および再配布が可能。各再利用時に出典・提供者名、取得日、取得元URLおよび変更・編集・新たな表現の表示を維持する。利用は無償で、個別申請・事前承認を要求する条項はない。 |

> Source: Geoanalitičari, Hypso_Struct_Settl, distributed through the Serbian Open Data Portal under the Serbian Open Data License (SODL).
>
> Boundary provenance: GeoSrbija open data, Republic Geodetic Authority (RGZ), as documented by the source provider.
>
> Download date: 2026-10-05. Based on the downloaded ZIP file timestamp (Asia/Tokyo).
>
> Adapted by Galuchat into map, name-dictionary and code-correspondence formats. Elevation statistics are omitted. This is not an official or endorsed product of the source provider.

## 本言語パックでの追加加工と照合資料

基準辞書のコード順・所属・階層を維持し、明示した採用・補正・転写・ASCII変換を行った。
通常形式GisWordBookと、原文・採用表記・ASCII結果の対照表、固定規則を作成した。
原典の帰属・利用条件、既存の加工履歴およびこの追加加工表示を再配布時も維持すること。

### 転写規則の参照元

United Nations Group of Experts on Geographical Names, Working Group on Romanization Systems,
[Serbian, version 4.0, March 2016](https://unstats.un.org/unsd/ungegn/working_groups/wg5/documents/wgrr4serbian.pdf)。1977年承認の対応表を規則として採用した。
本パッケージは原典Wordbookのキリル文字をこの方式で標準ラテン文字へ転写した加工物であり、原典提供者や国連の公認英語版ではない。
原典ラテン文字欄の括弧内に残るキリル文字を継承せず、全て原文から転写した。

### ASCII変換規則の参考データ

Unicode, Inc., [CLDR 48 Latin-ASCII](https://github.com/unicode-org/cldr/blob/release-48/common/transforms/Latin-ASCII.xml)。
Copyright © 1991-2013 Unicode, Inc. / Copyright © 2004-2025 Unicode, Inc.
本対象で必要な文字対応を固定表として採用した。[Unicode License V3](https://github.com/unicode-org/cldr/blob/release-48/LICENSE)（Unicode-3.0）の著作権・許諾表示を[下記](#unicode-license)に全文収録する。

## 注意

各利用条件はそれぞれの対象に適用され、SDK本体のライセンスで置き換えられない。
本NOTICEは原典の利用条件を置き換えず、新たな許諾や提供者の保証・推奨を示すものではない。
原典および加工物の正確性、完全性、最新性、特定目的への適合性は保証されない。

<a id="upstream-notice"></a>

## 対応元の地図パッケージのNOTICE（原文）

以下は対応元の地図パッケージの文書である。成果物一覧や同梱ファイルの記述は、この言語パックではなく、その地図パッケージを指す。

> # rs-undated-data-gov-rs-hypso-struct-settl-adm NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | セルビアGeoanalitičari集落区域 |
> | リリースパッケージID | `rs-undated-data-gov-rs-hypso-struct-settl-adm` |
> | リリース版・基準時点 | 2021-06-18公開のHypso_Struct_Settl配布物。行政界の基準日は未確認。公開日およびDBFの更新日を行政界基準日とは扱わない。 |
>
> `undated`は境界基準年が不詳であることを示し、現行・最新版を意味しない。
>
> このリリースパッケージは、以下に記載する原典データまたは上流成果物をGaluchat用に加工したものである。原典の提供者または権利者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### Geoanalitičari Hypso_Struct_Settl
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `data-spec.md`, `NOTICE.md`, `serbia_hypso_struct_settl-grid-512-100.wgsmapset.glc`, `serbia_hypso_struct_settl-grid-4096-1000.wgsmapset.glc`, `serbia_hypso_struct_settl-grid-8192-10000.wgsmapset.glc`, `serbia_hypso_struct_settl.giswordbook`, `serbia_hypso_struct_settl.utf16.giswordbook`, `serbia_hypso_struct_settl.names.csv` |
> | 入力データまたは上流成果物 | Хипсометријска структура (висинске зоне) општина и насеља（Hypsometric Structure (Altitudinal Zonality) of Municipalities and Settlements）の集落区域配布物Hypso_Struct_Settl。 |
> | 入力バージョン・基準時点 | 2021-06-18公開のHypso_Struct_Settl配布物。行政界の基準日は未確認。 |
> | 提供者・権利者 | 配布者はГеоаналитичари（Geoanalitičari）。付属解説による境界の出典はGeoSrbija – Open data of National Data Infrastructure、Republic Geodetic Authority（RGZ）。Geoanalitičariの配布物を採用し、RGZからの直接配布物とは表示しない。 |
> | 取得日 | 2026-10-05。取得したZIPのファイルスタンプに基づく（日本時間）。 |
> | 取得元 | 公式カタログ：[https://data.gov.rs/<wbr>sr/datasets/khipsomet<wbr>rijska-struktura-vis<wbr>inske-zone-opshtina-<wbr>i-naselja/](https://data.gov.rs/sr/datasets/khipsometrijska-struktura-visinske-zone-opshtina-i-naselja/)。固定配布URL：[https://geoanalitica<wbr>ri.github.io/depopul<wbr>acija/data/Indicator<wbr>_6/Hypso_Struct_Settl<wbr>.zip](https://geoanaliticari.github.io/depopulacija/data/Indicator_6/Hypso_Struct_Settl.zip)。 |
> | ライセンス・利用条件 | Serbian Open Data License 1.0（SODL）。公式カタログの当該データセットはlicenseに`sodl`を指定する。利用条件：[https://data.gov.rs/<wbr>sr/terms/](https://data.gov.rs/sr/terms/)。 |
> | 再配布条件 | 商用・非商用の複製、加工、結合および再配布が可能。各再利用時に出典・提供者名、取得日、取得元URLおよび変更・編集・新たな表現の表示を維持する。利用は無償で、個別申請・事前承認を要求する条項はない。 |
>
> 許諾根拠は、この配布物に対する公式カタログのSODL指定である：[https://data.gov.rs/<wbr>api/1/datasets/60cc<wbr>ea007de2729c7c41c0b1<wbr>/](https://data.gov.rs/api/1/datasets/60ccea007de2729c7c41c0b1/)。GeoSrbijaから別途取得する資料全般へ同じ指定を拡張しない。元のGeoSrbija資料の個別利用条件は未確認であり、RGZから別途許諾を取得した旨の表示は行わない。
>
> 原典の出典説明：[https://raw.githubus<wbr>ercontent.com/geoana<wbr>liticari/depopulacij<wbr>a/master/data/Indic<wbr>ator_6/INDICATOR%206<wbr>%20Hypsometric%20Str<wbr>ucture%20of%20munici<wbr>palities%20and%20set<wbr>tlements.pdf](https://raw.githubusercontent.com/geoanaliticari/depopulacija/master/data/Indicator_6/INDICATOR%206%20Hypsometric%20Structure%20of%20municipalities%20and%20settlements.pdf)。同解説は標高統計の出典としてEU-DEM version 1.1を挙げるが、本リリースには標高統計を収録しない。
>
> #### 必須帰属表示・加工表示
>
> SODLは固定の表示文言を指定せず、出典・提供者名、取得日、取得元URLおよび変更表示を要求する。再配布時は、少なくとも次の表示と上記の取得元・ライセンス参照を維持すること。取得日は実際の記録に基づいて表示する。
>
> > Source: Geoanalitičari, Hypso_Struct_Settl, distributed through the Serbian Open Data Portal under the Serbian Open Data License (SODL).
> >
> > Boundary provenance: GeoSrbija open data, Republic Geodetic Authority (RGZ), as documented by the source provider.
> >
> > Download date: 2026-10-05. Based on the downloaded ZIP file timestamp (Asia/Tokyo).
> >
> > Adapted by Galuchat into map, name-dictionary and code-correspondence formats. Elevation statistics are omitted. This is not an official or endorsed product of the source provider.
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 確認したSODL条件に原典ZIP・ライセンス全文・解説PDFの同梱指定はない。必要な出典・取得元・ライセンス参照および加工表示は本NOTICEに保持する。 |
>
> #### 加工内容
>
> * 集落区域と原典名称・識別コードを採用し、区域図・名称辞書・コード対応表へ変換する。標高帯別割合と平均標高は収録しない。
> * 各集落レコードの自治体名を採用し、自治体コードからの名称置換や現行コードへの補正は行わない。キリル文字・ラテン文字の名称表記を原典のまま保持する。
> * 投影座標をWGS 84経緯度へ変換し、区域を格子化する。原典の複数の図形部分および穴を保持し、別資料による水域・国境のクリップや区域の補完は行わない。
> * 原典提供者のロゴ・標章等は収録しない。
>
> ## 利用条件と注意
>
> 各成果物には、適用される出典・利用条件グループの条件がすべて適用される。必須帰属表示および加工表示を維持し、原典の利用条件に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> 原典および加工物の正確性、完全性、最新性、特定目的への適合性は保証されない。原典由来の権利条件は、SDK本体のライセンスによって置き換えられない。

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
