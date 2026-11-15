# be-2026-statbel-fgov-be-statistical-sectors-stat-sector-languagepack-en NOTICE

本パッケージは、`be-2026-statbel-fgov-be-statistical-sectors-stat-sector-rev1.zip`内の`belgium_statbel_2026.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、基準の表記からASCII表示へ加工したGaluchatの成果物である。

## 原典と利用条件

以下は、基準リリースの出典・版・利用条件・帰属表示を引き継いだ記録である。
既存の加工表示は上流での加工履歴を示し、本言語パックで追加した加工は次節に記載する。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

### Statbel Statistical sectors 2026

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | Statistical sectors 2026 / Secteurs statistiques 2026 / Statistische sectoren 2026。採用ファイルは`sh_statbel_statistical_sectors_3812_20260101.shp.zip`。境界・所属コード・3言語の名称および利用条件はこのZIPに同梱される。 |
| 入力バージョン・基準時点 | `sh_statbel_statistical_sectors_3812_20260101`。2026年1月1日基準、同梱説明書の日付は2026年6月8日。 |
| 提供者・権利者 | Statbel / Direction générale Statistique - Statistics Belgium（ベルギー統計局）。同梱説明書は自治体境界の作成元をFPS FinanceのGeneral Administration of Patrimonial Documentationと記載する。 |
| 取得日 | 未記録。 |
| 取得元 | 公式配布ページ：[https://statbel.fgov.be/fr/open-data/secteurs-statistiques-2026](https://statbel.fgov.be/fr/open-data/secteurs-statistiques-2026), オランダ語ページ：[https://statbel.fgov.be/nl/open-data/statistische-sectoren-2026](https://statbel.fgov.be/nl/open-data/statistische-sectoren-2026)。 |
| ライセンス・利用条件 | Statbel独自の「Licence open data」（2015年10月22日付）。原典のフランス語版・オランダ語版を以下の公式リンクで参照できる。公式フランス語版：[https://statbel.fgov.be/sites/default/files/files/opendata/Licence%20open%20data_FR.pdf](https://statbel.fgov.be/sites/default/files/files/opendata/Licence%20open%20data_FR.pdf), 公式オランダ語版：[https://statbel.fgov.be/sites/default/files/files/opendata/Licence%20open%20data_NL.pdf](https://statbel.fgov.be/sites/default/files/files/opendata/Licence%20open%20data_NL.pdf)。 |
| 再配布条件 | 出典（少なくとも提供者名）と原典の最終更新日を明示して、複製・加工・派生物作成・再配布および商用利用が可能。内容、出典、更新日について第三者を誤認させず、公式性または提供者の承認・推奨を示唆しない。利用は適法な目的で行う。条件違反時は利用許諾が自動終了する。 |

> Source: Statbel (Statistics Belgium), Statistical sectors 2026. Reference date: 2026-01-01. Source update date (accompanying explanatory note): 2026-06-08.
>
> Adapted by Galuchat. This is not an official Statbel product and is not endorsed by Statbel.

原典のライセンス本文は上記の公式リンクを参照する。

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

> # be-2026-statbel-fgov-be-statistical-sectors-stat-sector NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | ベルギー統計区 Statistical sectors 2026 |
> | リリースパッケージID | `be-2026-statbel-fgov-be-statistical-sectors-stat-sector` |
> | リリース版・基準時点 | 統計区は2026年1月1日基準。採用原典の同梱説明書は2026年6月8日付。 |
>
> このリリースパッケージは、以下に記載する原典データまたは上流成果物をGaluchat用に加工したものである。原典の提供者または権利者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### Statbel Statistical sectors 2026
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `data-spec.md`, `NOTICE.md`, `belgium_statbel_2026-grid-512-100.wgsmapset.glc`, `belgium_statbel_2026-grid-4096-1000.wgsmapset.glc`, `belgium_statbel_2026-grid-8192-10000.wgsmapset.glc`, `belgium_statbel_2026.giswordbook`, `belgium_statbel_2026.utf16.giswordbook`, `belgium_statbel_2026.names.csv`, `Licence open data_FR.pdf`, `Licence open data_NL.pdf` |
> | 入力データまたは上流成果物 | Statistical sectors 2026 / Secteurs statistiques 2026 / Statistische sectoren 2026。採用ファイルは`sh_statbel_statistical_sectors_3812_20260101.shp.zip`。境界・所属コード・3言語の名称および利用条件はこのZIPに同梱される。 |
> | 入力バージョン・基準時点 | `sh_statbel_statistical_sectors_3812_20260101`。2026年1月1日基準、同梱説明書の日付は2026年6月8日。 |
> | 提供者・権利者 | Statbel / Direction générale Statistique - Statistics Belgium（ベルギー統計局）。同梱説明書は自治体境界の作成元をFPS FinanceのGeneral Administration of Patrimonial Documentationと記載する。 |
> | 取得日 | 未記録。 |
> | 取得元 | 公式配布ページ：[https://<wbr>statbel.fgov.be/fr/<wbr>open-data/secteurs-<wbr>statistiques-2026](https://statbel.fgov.be/fr/open-data/secteurs-statistiques-2026), オランダ語ページ：[https://<wbr>statbel.fgov.be/nl/<wbr>open-data/<wbr>statistische-sectoren-<wbr>2026](https://statbel.fgov.be/nl/open-data/statistische-sectoren-2026)。 |
> | ライセンス・利用条件 | Statbel独自の「Licence open data」（2015年10月22日付）。採用ZIPに同梱されたフランス語版・オランダ語版を本パッケージにも収録する。公式フランス語版：[https://<wbr>statbel.fgov.be/<wbr>sites/default/files/<wbr>files/opendata/<wbr>Licence%20open%20<wbr>data_FR.pdf](https://statbel.fgov.be/sites/default/files/files/opendata/Licence%20open%20data_FR.pdf), 公式オランダ語版：[https://<wbr>statbel.fgov.be/<wbr>sites/default/files/<wbr>files/opendata/<wbr>Licence%20open%20<wbr>data_NL.pdf](https://statbel.fgov.be/sites/default/files/files/opendata/Licence%20open%20data_NL.pdf)。 |
> | 再配布条件 | 出典（少なくとも提供者名）と原典の最終更新日を明示して、複製・加工・派生物作成・再配布および商用利用が可能。内容、出典、更新日について第三者を誤認させず、公式性または提供者の承認・推奨を示唆しない。利用は適法な目的で行う。条件違反時は利用許諾が自動終了する。 |
>
> #### 必須帰属表示・加工表示
>
> ライセンスは提供者名および最終更新日の表示を求めるが、固定の表示文言は指定していない。本パッケージでは、採用原典の説明書に記載された日付を更新日の表示に用いる。再配布時は、少なくとも次の出典・日付情報を維持すること。
>
> > Source: Statbel (Statistics Belgium), Statistical sectors 2026. Reference date: 2026-01-01. Source update date (accompanying explanatory note): 2026-06-08.
> >
> > Adapted by Galuchat. This is not an official Statbel product and is not endorsed by Statbel.
>
> 独立した定型の加工表示義務はない。上記の加工・非公式性の表示は、原典と派生物を区別し、内容・出典・更新日に関する誤認や公的な承認の示唆を避けるために記載する。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | `Licence open data_FR.pdf` | 原典の独自利用条件全文を保持するため、採用ZIPのフランス語版を変更せず任意同梱する。ライセンス自体に全文同梱の指定はない。 |
> | `Licence open data_NL.pdf` | 同じ利用条件のオランダ語版を変更せず任意同梱する。ライセンス自体に全文同梱の指定はない。 |
>
> ライセンスはOGL、CC BYおよびODC-BYとの互換性を説明している。CC BYの版は同梱フランス語版では4.0、オランダ語版では2.0と記載されている。本NOTICEでは採用原典の独自ライセンスを適用条件として記録し、いずれかのCC BYが原典へ直接付与されたとは扱わない。
>
> #### 加工内容
>
> * 原典の統計区図形・所属コード・名称を採用し、原典コードを保持した区域図・名称辞書・多言語名称対応表へ変換した。別コードの同名統計区は区別する。
> * 投影座標からWGS 84経緯度へ変換し、辞書表示には原典のオランダ語名称を使用した。フランス語・ドイツ語名称も対応表に保持した。
> * 原典の県所属がない区域、飛地、複数の図形部分および穴を保持し、別資料による水域・国境の補正は行っていない。
>
> ## 利用条件と注意
>
> 各成果物には、適用される出典・利用条件グループの条件がすべて適用される。必須の出典・更新日表示を維持し、原典と加工物を混同させず、原典の利用条件に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> 原典および加工物の正確性、完全性、最新性または特定目的への適合性は保証されない。原典の継続提供も保証されず、再利用は利用者の責任で行う。原典ライセンスはベルギー法を準拠法とする。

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
