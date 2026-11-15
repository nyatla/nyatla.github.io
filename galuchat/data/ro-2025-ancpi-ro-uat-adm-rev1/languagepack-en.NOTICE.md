# ro-2025-ancpi-ro-uat-adm-languagepack-en NOTICE

本パッケージは、`ro-2025-ancpi-ro-uat-adm-rev1.zip`内の`romania_uat_2025.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、基準の表記からASCII表示へ加工したGaluchatの成果物である。

## 原典と利用条件

以下は、基準リリースの出典・版・利用条件・帰属表示を引き継いだ記録である。
既存の加工表示は上流での加工履歴を示し、本言語パックで追加した加工は次節に記載する。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

### ANCPI Unități administrativ-teritoriale

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | ANCPI Unități administrativ-teritoriale。区域形状・末端名称・種類はUnitate_administrativa_UAT、県名・県コードはUnitate_administrativa_judetのDBF属性。geo-spatial.orgによる県名補完済みの加工後製品ではなく、ANCPIの原典形式を使用する。 |
| 入力バージョン・基準時点 | 両原典のbeginVersが示す2025-03-26版。付属XMLの同期日や配布サーバーの更新日時を区域の基準日とは扱わない。 |
| 提供者・権利者 | Agenția Națională de Cadastru și Publicitate Imobiliară（ANCPI、ルーマニア国家地籍・不動産公示庁）。県DBFの配布経由はgeo-spatial.org。 |
| 取得日 | UAT原典の取得日は未記録。県DBFは2026-10-03取得。 |
| 取得元 | 公式提供画面：[https://geoportal.ancpi.ro/portal/apps/webappviewer/index.html?id=faeba2d173374445b1f13512bd477bb2](https://geoportal.ancpi.ro/portal/apps/webappviewer/index.html?id=faeba2d173374445b1f13512bd477bb2)。UATの実際の取得URLは未記録。県DBFの取得先：[https://services.geo-spatial.org/data/brute/institutii_romania/ancpi/limite_administrative/Unitate_administrativa_judet.dbf](https://services.geo-spatial.org/data/brute/institutii_romania/ancpi/limite_administrative/Unitate_administrativa_judet.dbf)。 |
| ライセンス・利用条件 | Licența de utilizare a informațiilor deschise（Set date spațiale: Unități administrativ-teritoriale）。Licența pentru o Guvernare Deschisă - OGL ROU 1.0を対象データに適用したANCPIの利用条件：[https://geoportal.ancpi.ro/portal/sharing/rest/content/items/8077dd16e957477d9cc9b457f5f17cac/data](https://geoportal.ancpi.ro/portal/sharing/rest/content/items/8077dd16e957477d9cc9b457f5f17cac/data)。県データに同条件を掲示するANCPIの提供情報：[https://geoportal.ancpi.ro/portal/home/item.html?id=640d6f6e2f9b410086b577d2f36eba7d](https://geoportal.ancpi.ro/portal/home/item.html?id=640d6f6e2f9b410086b577d2f36eba7d)。 |
| 再配布条件 | 複製・公開・配布・加工および商用・非商用の再利用が認められる。提供者の出典表示と、可能な範囲で公式原典URLを維持する。公式な立場・特別な関係を示唆せず、情報を歪めたり誤解を招く表示を行ったりしない。個人情報保護、法定の機密保持その他の強行法規に従う。個人情報、許諾者が権限を持たない第三者の権利、紋章等の除外対象へこの許諾を広げない。 |

> Conține informații publice în baza Licenței pentru Guvernare Deschisă v1.0
>
> Source: Agenția Națională de Cadastru și Publicitate Imobiliară (ANCPI), Unități administrativ-teritoriale, version 2025-03-26. County attributes obtained via geo-spatial.org.
>
> Adapted by Galuchat: association of county names by source codes, coordinate transformation, rasterisation and conversion to map, dictionary and code-table formats. This is not an official or endorsed product of ANCPI or geo-spatial.org.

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

> # ro-2025-ancpi-ro-uat-adm NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | ルーマニアANCPI地方行政区域（2025-03-26） |
> | リリースパッケージID | `ro-2025-ancpi-ro-uat-adm` |
> | リリース版・基準時点 | ANCPIのUnitate_administrativa_UATおよびUnitate_administrativa_judet、2025-03-26版。 |
>
> このリリースパッケージは、以下に記載する原典データまたは上流成果物をGaluchat用に加工したものである。原典の提供者または権利者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### ANCPI Unități administrativ-teritoriale
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `data-spec.md`, `NOTICE.md`, `romania_uat_2025-grid-512-100.wgsmapset.glc`, `romania_uat_2025-grid-4096-1000.wgsmapset.glc`, `romania_uat_2025-grid-8192-10000.wgsmapset.glc`, `romania_uat_2025.giswordbook`, `romania_uat_2025.utf16.giswordbook`, `romania_uat_2025.names.csv` |
> | 入力データまたは上流成果物 | ANCPI Unități administrativ-teritoriale。区域形状・末端名称・種類はUnitate_administrativa_UAT、県名・県コードはUnitate_administrativa_judetのDBF属性。geo-spatial.orgによる県名補完済みの加工後製品ではなく、ANCPIの原典形式を使用する。 |
> | 入力バージョン・基準時点 | 両原典のbeginVersが示す2025-03-26版。付属XMLの同期日や配布サーバーの更新日時を区域の基準日とは扱わない。 |
> | 提供者・権利者 | Agenția Națională de Cadastru și Publicitate Imobiliară（ANCPI、ルーマニア国家地籍・不動産公示庁）。県DBFの配布経由はgeo-spatial.org。 |
> | 取得日 | UAT原典の取得日は未記録。県DBFは2026-10-03取得。 |
> | 取得元 | 公式提供画面：[https://geoportal.an<wbr>cpi.ro/portal/apps/w<wbr>ebappviewer/index.h<wbr>tml?id=faeba2d173374<wbr>445b1f13512bd477bb2](https://geoportal.ancpi.ro/portal/apps/webappviewer/index.html?id=faeba2d173374445b1f13512bd477bb2)。UATの実際の取得URLは未記録。県DBFの取得先：[https://services.geo<wbr>-spatial.org/data/br<wbr>ute/institutii_roman<wbr>ia/ancpi/limite_admi<wbr>nistrative/Unitate_a<wbr>dministrativa_judet.<wbr>dbf](https://services.geo-spatial.org/data/brute/institutii_romania/ancpi/limite_administrative/Unitate_administrativa_judet.dbf)。 |
> | ライセンス・利用条件 | Licența de utilizare a informațiilor deschise（Set date spațiale: Unități administrativ-teritoriale）。Licența pentru o Guvernare Deschisă - OGL ROU 1.0を対象データに適用したANCPIの利用条件：[https://geoportal.an<wbr>cpi.ro/portal/sharin<wbr>g/rest/content/item<wbr>s/8077dd16e957477d9c<wbr>c9b457f5f17cac/data](https://geoportal.ancpi.ro/portal/sharing/rest/content/items/8077dd16e957477d9cc9b457f5f17cac/data)。県データに同条件を掲示するANCPIの提供情報：[https://geoportal.an<wbr>cpi.ro/portal/home/i<wbr>tem.html?id=640d6f6e<wbr>2f9b410086b577d2f36e<wbr>ba7d](https://geoportal.ancpi.ro/portal/home/item.html?id=640d6f6e2f9b410086b577d2f36eba7d)。 |
> | 再配布条件 | 複製・公開・配布・加工および商用・非商用の再利用が認められる。提供者の出典表示と、可能な範囲で公式原典URLを維持する。公式な立場・特別な関係を示唆せず、情報を歪めたり誤解を招く表示を行ったりしない。個人情報保護、法定の機密保持その他の強行法規に従う。個人情報、許諾者が権限を持たない第三者の権利、紋章等の除外対象へこの許諾を広げない。 |
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、少なくとも次の表示を維持すること。
>
> > Conține informații publice în baza Licenței pentru Guvernare Deschisă v1.0
> >
> > Source: Agenția Națională de Cadastru și Publicitate Imobiliară (ANCPI), Unități administrativ-teritoriale, version 2025-03-26. County attributes obtained via geo-spatial.org.
> >
> > Adapted by Galuchat: association of county names by source codes, coordinate transformation, rasterisation and conversion to map, dictionary and code-table formats. This is not an official or endorsed product of ANCPI or geo-spatial.org.
>
> 第1段落は、個別の出典声明がない場合等に原典利用条件が定める表示文言である。第2・第3段落は本リリースの出典・加工表示であり、提供者が本加工物向けに指定した固定文言ではない。上記表示とともに、次の原典・利用条件へのリンクを維持する。
>
> 原典：[https://geoportal.an<wbr>cpi.ro/portal/apps/w<wbr>ebappviewer/index.h<wbr>tml?id=faeba2d173374<wbr>445b1f13512bd477bb2](https://geoportal.ancpi.ro/portal/apps/webappviewer/index.html?id=faeba2d173374445b1f13512bd477bb2)。利用条件：[https://geoportal.an<wbr>cpi.ro/portal/sharin<wbr>g/rest/content/item<wbr>s/8077dd16e957477d9c<wbr>c9b457f5f17cac/data](https://geoportal.ancpi.ro/portal/sharing/rest/content/items/8077dd16e957477d9cc9b457f5f17cac/data)。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 確認した条件に原典Shapefile・付属XML・ライセンス全文の同梱指定はない。出典・利用条件への参照と必要な帰属・加工表示は本NOTICEに保持する。 |
>
> #### 加工内容
>
> * 原典のUATを採用し、ブカレストのセクターも保持する。原典コードによる所属関係から、同版の県DBFの名称を関連付ける。県境の線データLimita_administrativa_judetやINSのSIRUTAは補完原典として使用しない。
> * 投影座標系定義を正規化し、WGS 84経緯度へ変換する。区域図・名称辞書・コード対応表へ変換し、区域図の値を辞書コードに対応付ける。
> * 原典の名称・末端区域の種類を保持し、辞書をUTF-8・UTF-16LEへ転記する。別資料による水域・国境の補正は行わない。
>
> ## 利用条件と注意
>
> 各成果物には、適用される出典・利用条件グループの条件がすべて適用される。必須帰属表示および加工表示を維持し、原典の利用条件に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> 原典およびGaluchatによる加工物の正確性、完全性、最新性、特定目的への適合性は保証しない。ANCPIの公開データを使用していることは、本加工物が公式・公認成果物であることを意味しない。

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
