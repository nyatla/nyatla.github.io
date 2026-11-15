# world-2024-geoboundaries-org-cgaz-adm-languagepack-en NOTICE

本パッケージは、`world-2024-geoboundaries-org-cgaz-adm-rev2.zip`内の
`geoboundaries-cgaz-best-admin.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、Galuchatによる加工物である。

## 原典と利用条件

| 項目 | 内容 |
| --- | --- |
| 原典 | geoBoundaries Comprehensive Global Administrative Zones（CGAZ）ADM2 global Shapefile |
| 原典版・基準時点 | 版番号なし。受領したZIPのメンバー日時は2024-04-20。 |
| 提供者・権利者 | William & Mary geoLab、geoBoundaries community |
| 取得日 | 基準パッケージに記録された原典取得日は2026-07-25。 |
| 取得元 | [geoBoundaries global downloads](https://www.geoboundaries.org/globalDownloads.html) |
| ライセンス・再配布条件 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。帰属、原典・ライセンスへのリンク、変更表示を維持し、許諾された利用を制限する追加条件・技術的制限を課さない。 |

> Contains information from geoBoundaries, produced by the William & Mary geoLab and the geoBoundaries community, licensed under CC BY 4.0. Adapted for Galuchat.

提供元が推奨する引用文献:

Runfola, D. et al. (2020). geoBoundaries: A global database of political administrative boundaries.
PLOS ONE 15(4): e0231866. https://doi.org/10.1371/journal.pone.0231866

対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

## 加工表示

上流のGaluchatパッケージは区域選択、ID付与、地図・辞書の製造に加え、受領したCGAZ ZIPのバイト列のみから14件の名称文字化けを修復している。
本言語パックはその修復済み辞書のラテン文字名称を固定した文字対応表でASCII化し、同じコード順・3スロットのGisWordBookを再構成した。
原典の`?`・末尾`*`と名称空欄時のshapeID表示を引き継いでいる。国別GeoJSON、他機関の名称、翻訳辞書、推定による補完は使用していない。
原典の帰属・利用条件、上流の加工履歴および本加工表示を再配布時も維持すること。

## 文字変換規則の参考データ

Unicode, Inc., [CLDR 48 Latin-ASCII](https://github.com/unicode-org/cldr/blob/release-48/common/transforms/Latin-ASCII.xml)。
Copyright © 1991-2013 Unicode, Inc. / Copyright © 2004-2025 Unicode, Inc.
必要なラテン文字対応を固定表として使用し、`Ø`の大文字対応および2名称に含まれる記号の扱いを製造キットの生成仕様書へ記録した。
[Unicode License V3](https://github.com/unicode-org/cldr/blob/release-48/LICENSE)（Unicode-3.0）の著作権・許諾表示を[下記](#unicode-license)に全文収録する。
利用者にCLDR本体やICU実行環境を要求するものではない。

## 注意

原典の名称欠損と境界・名称の非権威性は、この言語パックで解消されない。
原典とUnicodeの条件はそれぞれの対象へ適用され、SDK本体のライセンスで置き換えられない。
本NOTICEは原典の利用条件を置き換えず、新たな許諾や提供元の保証・推奨を示すものではない。

<a id="upstream-notice"></a>

## 対応元の地図パッケージのNOTICE（原文）

以下は対応元の地図パッケージの文書である。成果物一覧や同梱ファイルの記述は、この言語パックではなく、その地図パッケージを指す。

> # world-2024-geoboundaries-org-cgaz-adm NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | geoBoundaries CGAZ best-available行政区域データ |
> | リリースパッケージID | `world-2024-geoboundaries-org-cgaz-adm` |
> | リリース版・基準時点 | CGAZ ADM2（版番号なし） |
>
> このリリースパッケージは、William & Mary geoLabおよびgeoBoundaries communityが提供するComprehensive Global Administrative Zones（CGAZ）をGaluchat用に加工したものである。提供者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### geoBoundaries Comprehensive Global Administrative Zones
>
> このグループは、リリースパッケージに含まれるCGAZ由来の全成果物に適用する。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `NOTICE.md`を除く、data-spec.md第2章に列挙した全成果物 |
> | 入力データまたは上流成果物 | Comprehensive Global Administrative Zones（CGAZ）ADM2 global Shapefile |
> | 入力バージョン・基準時点 | 版番号のないスナップショット。入力アーカイブのSHA-256は`598f6c70893d60a35b96eb0dc31fd1c045e69177e4b8203407710306f6585de1`、メンバー日時は2024-04-20。 |
> | 提供者・権利者 | William & Mary geoLab、geoBoundaries community |
> | 取得日 | 2026-07-25 |
> | 取得元 | [https://www.geoboundaries.org/<wbr>globalDownloads.html](https://www.geoboundaries.org/globalDownloads.html) |
> | ライセンス・利用条件 | [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)。[geoBoundariesの利用案内](https://www.geoboundaries.org/index.html#getData)および[プロジェクトのライセンス表示](https://github.com/wmgeolab/geoBoundaries/blob/main/LICENSE)を参照。 |
> | 再配布条件 | 適切なクレジット、原典およびライセンスへのリンクならびに加工した旨の表示を維持し、ライセンスが認める利用を制限する追加条件または技術的制限を課さない。 |
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、少なくとも次の表示を維持すること。
>
> > Contains information from geoBoundaries, produced by the William & Mary geoLab and the geoBoundaries community, licensed under CC BY 4.0. Adapted for Galuchat.
>
> 原典を研究・分析で利用する場合、提供元は次の論文の引用を推奨している。
>
> > Runfola, D. et al. (2020). geoBoundaries: A global database of political administrative boundaries. PLOS ONE 15(4): e0231866. https://doi.org/10.1371/journal.pone.0231866
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 提供元が本リリースへの別ファイルの同梱を求める条件は確認されていない。 |
>
> #### 加工内容
>
> * shapeGroupごとに`ADM2`、`ADM1`、`ADM0`、`DISP`の順で利用可能な区域を選択した。
> * 採用区域へ`GBCGAZ_ID`を割り当て、同じコード空間を持つGisWordBookを作成した。
> * 受領したCGAZ ZIPのバイト列だけから、14件の名称文字化けを可逆的に修復した。別配布データによる名称補完は行っていない。
> * 原典図形を緯度経度格子へ分割・ラスタ化し、WGSMapSetへ変換・圧縮した。
>
> ## 利用条件と注意
>
> 各成果物には、上記の出典・利用条件が適用される。必須帰属表示および加工表示を維持し、CC BY 4.0に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> CGAZは簡略化された全球合成データであり、係争地域にはgeoBoundariesが採用する定義が用いられる。行政境界および名称は、すべての国・地域について権威あるものとは限らない。本リリースパッケージについて、正確性、完全性、最新性または特定目的への適合性を保証しない。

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
