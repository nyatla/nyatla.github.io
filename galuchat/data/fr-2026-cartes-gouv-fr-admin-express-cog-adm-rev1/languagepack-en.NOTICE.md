# fr-2026-cartes-gouv-fr-admin-express-cog-adm-languagepack-en NOTICE

本パッケージは、`fr-2026-cartes-gouv-fr-admin-express-cog-adm-rev1.zip`内の`france_admin_2026.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、基準の表記からASCII表示へ加工したGaluchatの成果物である。

## 原典と利用条件

以下は、基準リリースの出典・版・利用条件・帰属表示を引き継いだ記録である。
既存の加工表示は上流での加工履歴を示し、本言語パックで追加した加工は次節に記載する。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

### IGN ADMIN EXPRESS COG 4.0

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | ADMIN EXPRESS COG。採用レイヤはRégion、Département、Commune、Arrondissement municipal、および補助参照のCollectivité territoriale。 |
| 入力バージョン・基準時点 | `ADMIN-EXPRESS-COG_4-0__GEOPARQUET_WGS84G_FRA_2026-01-01`。行政区域の基準時点は2026-01-01。 |
| 提供者・権利者 | Institut national de l'information géographique et forestière（IGN）。行政コード・名称はINSEEのCode officiel géographique（COG）に整合する。 |
| 取得日 | 未記録 |
| 取得元 | [https://cartes.gouv.fr/rechercher-une-donnee/dataset/IGNF_ADMIN-EXPRESS](https://cartes.gouv.fr/rechercher-une-donnee/dataset/IGNF_ADMIN-EXPRESS)、[https://cartes.gouv.fr/aide/fr/partenaires/ign/generalites-ign/actualites/2026-06-flatgeobuf-geoparquet/](https://cartes.gouv.fr/aide/fr/partenaires/ign/generalites-ign/actualites/2026-06-flatgeobuf-geoparquet/)。版固定の配布先は下記。 |
| ライセンス・利用条件 | Licence Ouverte / Open Licence version 2.0（Etalab）。[https://www.data.gouv.fr/datasets/admin-express-admin-express-cog-admin-express-cog-carto-admin-express-cog-carto-pe-admin-express-cog-carto-plus-pe](https://www.data.gouv.fr/datasets/admin-express-admin-express-cog-admin-express-cog-carto-admin-express-cog-carto-pe-admin-express-cog-carto-plus-pe)、[https://www.etalab.gouv.fr/wp-content/uploads/2017/04/ETALAB-Licence-Ouverte-v2.0.pdf](https://www.etalab.gouv.fr/wp-content/uploads/2017/04/ETALAB-Licence-Ouverte-v2.0.pdf)。 |
| 再配布条件 | 複製・加工・再配布・商用利用が認められる。出典（少なくとも提供者名）と使用した情報の更新日を明示し、提供元の公認・推奨を示唆しないこと。情報の内容・出典・更新日について利用者を誤認させないこと。 |

> Source: IGN, ADMIN EXPRESS COG 4.0, edition 2026-01-01.
>
> Derived and processed by Galuchat. Not endorsed by IGN or INSEE.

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

> # fr-2026-cartes-gouv-fr-admin-express-cog-adm NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | France IGN ADMIN EXPRESS COG 4.0（2026-01-01） |
> | リリースパッケージID | `fr-2026-cartes-gouv-fr-admin-express-cog-adm` |
> | リリース版・基準時点 | ADMIN EXPRESS COG 4.0、2026-01-01版、WGS84G / FRA、GeoParquet版。 |
>
> このリリースパッケージは、以下に記載するIGNの行政区域データをGaluchat用に加工したものである。原典の提供者または権利者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### IGN ADMIN EXPRESS COG 4.0
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。文書については、その中の原典由来の情報に適用する。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `france_admin_2026-grid-512-100.wgsmapset.glc`, `france_admin_2026-grid-1024-1000.wgsmapset.glc`, `france_admin_2026-grid-8192-10000.wgsmapset.glc`, `france_admin_2026.giswordbook`, `france_admin_2026.utf16.giswordbook`, `france_admin_2026.names.csv`, `data-spec.md`, `NOTICE.md` |
> | 入力データまたは上流成果物 | ADMIN EXPRESS COG。採用レイヤはRégion、Département、Commune、Arrondissement municipal、および補助参照のCollectivité territoriale。 |
> | 入力バージョン・基準時点 | `ADMIN-EXPRESS-COG_4-0__GEOPARQUET_WGS84G_FRA_2026-01-01`。行政区域の基準時点は2026-01-01。 |
> | 提供者・権利者 | Institut national de l'information géographique et forestière（IGN）。行政コード・名称はINSEEのCode officiel géographique（COG）に整合する。 |
> | 取得日 | 未記録 |
> | 取得元 | [https://cartes.gouv.<wbr>fr/rechercher-une-do<wbr>nnee/dataset/IGNF_AD<wbr>MIN-EXPRESS](https://cartes.gouv.fr/rechercher-une-donnee/dataset/IGNF_ADMIN-EXPRESS)、[https://cartes.gouv.<wbr>fr/aide/fr/partenair<wbr>es/ign/generalites-i<wbr>gn/actualites/2026-0<wbr>6-flatgeobuf-geoparq<wbr>uet/](https://cartes.gouv.fr/aide/fr/partenaires/ign/generalites-ign/actualites/2026-06-flatgeobuf-geoparquet/)。版固定の配布先は下記。 |
> | ライセンス・利用条件 | Licence Ouverte / Open Licence version 2.0（Etalab）。[https://www.data.gou<wbr>v.fr/datasets/admin-<wbr>express-admin-expres<wbr>s-cog-admin-express-<wbr>cog-carto-admin-expr<wbr>ess-cog-carto-pe-adm<wbr>in-express-cog-carto<wbr>-plus-pe](https://www.data.gouv.fr/datasets/admin-express-admin-express-cog-admin-express-cog-carto-admin-express-cog-carto-pe-admin-express-cog-carto-plus-pe)、[https://www.etalab.g<wbr>ouv.fr/wp-content/up<wbr>loads/2017/04/ETALAB<wbr>-Licence-Ouverte-v2.<wbr>0.pdf](https://www.etalab.gouv.fr/wp-content/uploads/2017/04/ETALAB-Licence-Ouverte-v2.0.pdf)。 |
> | 再配布条件 | 複製・加工・再配布・商用利用が認められる。出典（少なくとも提供者名）と使用した情報の更新日を明示し、提供元の公認・推奨を示唆しないこと。情報の内容・出典・更新日について利用者を誤認させないこと。 |
>
> 版固定のGeoParquet配布先：
>
> * [https://data.geopf.f<wbr>r/chunk/telechargeme<wbr>nt/resource/ADMIN-EX<wbr>PRESS-COG-PARTIEL/AD<wbr>MIN-EXPRESS-COG_4-0_<wbr>_GEOPARQUET_WGS84G_F<wbr>RA_2026-01-01?page=1<wbr>&limit=50](https://data.geopf.fr/chunk/telechargement/resource/ADMIN-EXPRESS-COG-PARTIEL/ADMIN-EXPRESS-COG_4-0__GEOPARQUET_WGS84G_FRA_2026-01-01?page=1&limit=50)
> * [https://data.geopf.f<wbr>r/chunk/telechargeme<wbr>nt/download/ADMIN-EX<wbr>PRESS-COG-PARTIEL/AD<wbr>MIN-EXPRESS-COG_4-0_<wbr>_GEOPARQUET_WGS84G_F<wbr>RA_2026-01-01/region<wbr>.parquet](https://data.geopf.fr/chunk/telechargement/download/ADMIN-EXPRESS-COG-PARTIEL/ADMIN-EXPRESS-COG_4-0__GEOPARQUET_WGS84G_FRA_2026-01-01/region.parquet), [https://data.geopf.f<wbr>r/chunk/telechargeme<wbr>nt/download/ADMIN-EX<wbr>PRESS-COG-PARTIEL/AD<wbr>MIN-EXPRESS-COG_4-0_<wbr>_GEOPARQUET_WGS84G_F<wbr>RA_2026-01-01/depart<wbr>ement.parquet](https://data.geopf.fr/chunk/telechargement/download/ADMIN-EXPRESS-COG-PARTIEL/ADMIN-EXPRESS-COG_4-0__GEOPARQUET_WGS84G_FRA_2026-01-01/departement.parquet), [https://data.geopf.f<wbr>r/chunk/telechargeme<wbr>nt/download/ADMIN-EX<wbr>PRESS-COG-PARTIEL/AD<wbr>MIN-EXPRESS-COG_4-0_<wbr>_GEOPARQUET_WGS84G_F<wbr>RA_2026-01-01/commun<wbr>e.parquet](https://data.geopf.fr/chunk/telechargement/download/ADMIN-EXPRESS-COG-PARTIEL/ADMIN-EXPRESS-COG_4-0__GEOPARQUET_WGS84G_FRA_2026-01-01/commune.parquet), [https://data.geopf.f<wbr>r/chunk/telechargeme<wbr>nt/download/ADMIN-EX<wbr>PRESS-COG-PARTIEL/AD<wbr>MIN-EXPRESS-COG_4-0_<wbr>_GEOPARQUET_WGS84G_F<wbr>RA_2026-01-01/arrond<wbr>issement_municipal.p<wbr>arquet](https://data.geopf.fr/chunk/telechargement/download/ADMIN-EXPRESS-COG-PARTIEL/ADMIN-EXPRESS-COG_4-0__GEOPARQUET_WGS84G_FRA_2026-01-01/arrondissement_municipal.parquet), [https://data.geopf.f<wbr>r/chunk/telechargeme<wbr>nt/download/ADMIN-EX<wbr>PRESS-COG-PARTIEL/AD<wbr>MIN-EXPRESS-COG_4-0_<wbr>_GEOPARQUET_WGS84G_F<wbr>RA_2026-01-01/collec<wbr>tivite_territoriale.<wbr>parquet](https://data.geopf.fr/chunk/telechargement/download/ADMIN-EXPRESS-COG-PARTIEL/ADMIN-EXPRESS-COG_4-0__GEOPARQUET_WGS84G_FRA_2026-01-01/collectivite_territoriale.parquet)
>
> これらは公式配布案内の版固定エンドポイントに従う参照先であり、ローカル素材の実際の取得日時・取得経路は未記録である。
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、少なくとも次の表示を維持すること。
>
> > Source: IGN, ADMIN EXPRESS COG 4.0, edition 2026-01-01.
> >
> > Derived and processed by Galuchat. Not endorsed by IGN or INSEE.
>
> この文言は、出典・更新日の表示条件を満たし、Galuchatによる加工物と明示するための本リリースの表示である。提供元が指定した定型引用文ではない。適用するライセンスはLicence Ouverte 2.0であり、CC BYなどの別ライセンスへ読み替えない。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 確認したLicence Ouverte 2.0には、ライセンス全文・原典アーカイブ・製品説明書の同梱義務はない。出典・更新日・加工表示と利用条件への参照を本NOTICEに保持する。 |
>
> #### 加工内容
>
> * CommuneとArrondissement municipalを採用し、Paris・Lyon・Marseilleの親Communeの区域面を、その子の市内行政区の区域面で置換した。
> * 原典コードによってRégion・Département・親Communeの名称を対応付けた。存在しない上位階層を補作せず、旧・委任Communeは独立した区域として採用していない。
> * GeoParquetのWGS 84経緯度を保持してShapefileへ変換した。名称辞書と原典コードとの対応表を作成し、別の海岸線・水域マスクは適用していない。
>
> ## 利用条件と注意
>
> 各成果物には、適用される出典・利用条件グループの条件がすべて適用される。必須帰属表示および加工表示を維持し、原典の利用条件に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> 原典はライセンスに定める範囲で現状のまま提供される。IGN・INSEEによる本加工物の公認・保証を意味せず、Galuchatも正確性、完全性、最新性または特定目的への適合性を保証しない。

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
