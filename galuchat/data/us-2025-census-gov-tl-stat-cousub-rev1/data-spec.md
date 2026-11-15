# U.S. Census Bureau 2025 TIGER/Line County Subdivisions

## 1. 概要

米国国勢調査局の2025年版TIGER/Line® County Subdivisionsを採用した区域図と名称辞書を収録する。辞書は州・州相当区域、County・County Equivalent、County Subdivisionの3階層を返し、所属Countyと末端区域の種別を名称から分離した属性として持つ。

| 項目 | 内容 |
| --- | --- |
| データセット名 | U.S. Census Bureau 2025 TIGER/Line County Subdivisions |
| リリースパッケージID | `us-2025-census-gov-tl-stat-cousub` |
| 対象地域 | 50州、District of Columbia、Puerto Ricoおよび4つのIsland Areas。詳細は第1.3節。 |
| 対象区域 | County Subdivisionおよびその相当区域、計36,498区域。 |
| 入力座標系 | 原典の公称座標系はNAD83経緯度（EPSG:4269）。 |
| 出力座標系 | WGS 84互換経緯度。格子座標はEPSG:4326として扱う。 |
| 座標変換 | 本土等は`NAD83 to WGS 84 (1)`、Alaska西部Aleutian Islandsは同`(2)`、Hawaiiは同`(3)`により変換する。Puerto Ricoと4つのIsland Areasは、原典の公表経緯度値を維持してWGS 84互換として扱い、厳密な測地系変換とはしない。 |
| 原典版・基準時点 | 2025 TIGER/Line Shapefiles。境界・名称の基準日は2025-01-01。 |

### 1.1 対象範囲

原典の全County Subdivisionを採用する。Minor Civil Division（MCD）、Census County Division（CCD）、AlaskaのCensus Subarea、Unorganized Territory（UT）および未定義区域を含む。行政上の区域と統計上の区域が混在するため、末端区域を全国一律の自治体と解釈しない。

各末端区域は原典コードが示す一つのCounty・County Equivalentと、その州・州相当区域に所属する。上位区域名と種別は同じ2025年版のCountyおよびStateから採用し、別系統のPlaceやCensus Tractは階層に追加しない。

### 1.2 水域の扱い

| 水域 | クリップ方式 | データとしての意味 |
| --- | --- | --- |
| 外水面 | NONE | 原典の区域面に含まれる沿岸水域を保持し、別の海岸線による除外は行わない。沿岸の未定義水域区域も含む。 |
| 内水面 | NONE | 原典の区域面に含まれる湖沼・河川等を保持し、別の水域マスクによる除外は行わない。湖面等の未定義水域区域も含む。 |

`CLASSFP=Z9`、`COUSUBFP=00000`の未定義水域138区域も、それぞれ区域として保持する。これらは水面だけの区域だが、その他の区域にも水域が含まれる。

### 1.3 領域・境界

50州とDistrict of Columbiaに加え、Puerto Rico、American Samoa、Guam、Commonwealth of the Northern Mariana Islands、United States Virgin Islandsを収録する。AlaskaのAleutian Islandsを含む。これら以外の海外領域・島嶼等は収録しない。

| 項目 | 扱い | データとしての意味・備考 |
| --- | --- | --- |
| 国境側の境界 | 原典準拠 | Canada・Mexicoに接する区間は原典区域の境界に従い、別の国境資料で補正しない。陸上の国境に接しない地域は該当なし。 |
| 対象領域外 | 背景値 | 採用するCounty Subdivision面の外側。 |
| 対象領域内の未割当地点 | 背景値 | 採用面の穴・区域間の隙間にある地点、またはサンプリングで区域が選ばれなかった地点。 |

背景値だけでは領域外と内部の未割当地点を区別できず、区域コードがあることも陸地であることを意味しない。第1.2節の未定義水域区域は`names.csv`の原典属性から特定できるが、全画素の水陸を判別することはできない。

Aleutian Islandsは180度経線の両側に分布する。単純な全体boundsを連続した対象領域として解釈しない。

格子化により境界のずれや背景画素が生じ得る。区域図の境目を正確な国境線・原典のベクトル境界として使用しない。

### 1.4 ID・コード空間

| 項目 | 定義 |
| --- | --- |
| 原典ID | `GEOID`。`STATEFP`（2桁）、`COUNTYFP`（3桁）、`COUSUBFP`（5桁）を連結した10桁の文字列で、先頭ゼロを保持する。 |
| 原典ID値 | rawGisRasterの値は`GRVALUE`。10桁の`GEOID`昇順に1～36,498を割り当てた整数で、`int(GEOID)`ではない。 |
| 背景値 | `0`。区域コードが割り当てられていない地点を表し、辞書レコードを指さない。対象領域と背景になる条件は第1.3節を参照。 |
| GisWordBookコード | 原典GEOIDごとに、上記と同じ順序で1～36,498を採番する。表示名・属性が一致する別GEOIDも集約しない。 |
| マップコード | 同梱GisWordBookのコード。WordBookのレコード位置はコードから1を引いた値で、`names.csv`の`wordbook_code`に対応する。本版では`GRVALUE`と同値。 |

---

## 2. リリースパッケージ構成ファイル

単一の`us-2025-census-gov-tl-stat-cousub-rev1.zip`に、次の8ファイルをZIP直下へ収録する。

### /

| ファイル名 | 形式 | 内容 |
| --- | --- | --- |
| `data-spec.md` | Markdown, UTF-8 | 本リリースの構成、データ内容および性能値。 |
| `NOTICE.md` | Markdown, UTF-8 | 原典由来の出典、ライセンス・再配布条件、必須表示、承認・許諾および加工表示。 |
| `tl_2025_us_cousub_WGS84-grid-512-100.wgsmapset.glc` | WGSMapSet/3 + GI01 | WGS 84互換経緯度を1/100度単位でサンプリングしたCounty Subdivision区域図。 |
| `tl_2025_us_cousub_WGS84-grid-8192-1000.wgsmapset.glc` | WGSMapSet/3 + GI01 | WGS 84互換経緯度を1/1000度単位でサンプリングしたCounty Subdivision区域図。 |
| `tl_2025_us_cousub_WGS84-grid-16384-10000.wgsmapset.glc` | WGSMapSet/3 + GI01 | WGS 84互換経緯度を1/10000度単位でサンプリングしたCounty Subdivision区域図。 |
| `tl_2025_us_cousub.giswordbook` | GisWordBook/0、UTF-8 | 第3.2節の区域3スロットと属性2スロットを持つ辞書。 |
| `tl_2025_us_cousub.utf16.giswordbook` | GisWordBook/0、UTF-16LE | 同じコード空間とStringSetを持つUTF-16LE辞書。 |
| `tl_2025_us_cousub.names.csv` | CSV、UTF-8 | 辞書コード、原典ID、所属、名称、種別および原典属性の対応表。 |

`NOTICE.md`は、この章に列挙したファイルごとに適用する原典由来の権利情報を定義する。区域、値体系、空間表現およびWGSMapSetの生成パラメータはこの文書を正とし、NOTICE.mdには重複して記載しない。

---

## 3. 区画データ

### 3.1 論理データ要素

| データ要素 | 内容 |
| --- | --- |
| 区域地図 | 第1.3節の対象領域で、County Subdivisionを第1.4節のマップコードで表す。 |
| GisWordBook | 区域3スロット・属性2スロットの固定深度5。両文字コード版は同じコード順・表示値を持つ。 |
| names.csv | `wordbook_code`, `direct_value`, `STATEFP`, `COUNTYFP`, `COUSUBFP`, `GEOID`, `state_name`, `county_geoid`, `county_name`, `county_lsad`, `county_type`, `NAME`, `NAMELSAD`, `LSAD`, `cousub_type`, `CLASSFP`, `FUNCSTAT`, `COUSUBNS`, `ALAND`, `AWATER`の20列。原典GEOIDごとに1行を持ち、原典の識別子・分類コードは文字列として先頭ゼロを保持する。 |
| codemap | 不要。`GRVALUE`がGisWordBookコードと一致するため、別の値変換表は持たない。 |

`county_geoid`は所属Countyの5桁GEOID、`county_name`と`county_lsad`は同区域の原典`NAME`と`LSAD`を表す。`county_type`と`cousub_type`は第3.2節の表示用種別、`direct_value`は`GRVALUE`である。その他の大文字列名はCOUSUB原典の属性に対応し、`ALAND`・`AWATER`の単位は平方メートルとする。

### 3.2 StringSet

| スロット | 意味 | 省略可否 |
| --- | --- | --- |
| 区域1 | 原典Stateの`NAME`による州・州相当区域名。 | 不可 |
| 区域2 | 原典Countyの`NAME`によるCounty・County Equivalent名。 | 不可 |
| 区域3 | 原典COUSUBの`NAME`による末端区域名。 | 不可 |
| 属性1 | 末端COUSUBの所属情報としてのCounty種別。所属Countyの`LSAD`に対応する`County`, `Parish`, `Planning Region`等の表示名。 | 可（種別表記のない場合は空文字列） |
| 属性2 | 末端COUSUBの種別。COUSUBの`LSAD`に対応する`town`, `township`, `CCD`等の表示名。 | 可（種別表記のない場合は空文字列） |

共通の国名ノードは含めない。種別は同じ原典版の`NAMELSAD`で使われる表記・大文字小文字を保持し、名称に対する前置・後置の位置指示は格納しない。`LSAD=00`は種別スロットを空文字列とし、名称や区域コードは失わない。

名称は原典の`NAME`をそのまま採用し、種別らしい語を名称から独自に削除しない。表示5スロットが完全に一致する別区域もあり、StringSetだけでは区域を一意に識別できない。区域の識別には第1.4節のコードと原典IDを用いる。

## 4. WGSMapSet生成パラメータ

### tl_2025_us_cousub_WGS84-grid-512-100.wgsmapset.glc

#### サンプリング方式

| 項目 | 値 | 備考 |
| --- | --- | --- |
| sampling | MAX_AREA | セルと交差する面積が最大の区域を選ぶ。 |
| minimum rate | 0.01 | 全区域との交差面積合計がセル面積の1%以下なら背景値`0`。 |

#### WGSMapSet格納方式

| 項目 | 値 | 備考 |
| --- | --- | --- |
| palette / block format / 圧縮 | auto / all / lzss | WGSMap/3 + GI01をWGSMapSet/3へ格納。 |
| unit-inv | 100 | 1/100度単位。 |
| SHP grid cell-size | 512 | Shapefile分割格子のセルサイズ。 |
| block-size | 512 | WGSMap格納ブロックサイズ。 |

### tl_2025_us_cousub_WGS84-grid-8192-1000.wgsmapset.glc

#### サンプリング方式

| 項目 | 値 | 備考 |
| --- | --- | --- |
| sampling | MAX_AREA | セルと交差する面積が最大の区域を選ぶ。 |
| minimum rate | 0.01 | 全区域との交差面積合計がセル面積の1%以下なら背景値`0`。 |

#### WGSMapSet格納方式

| 項目 | 値 | 備考 |
| --- | --- | --- |
| palette / block format / 圧縮 | auto / all / lzss | WGSMap/3 + GI01をWGSMapSet/3へ格納。 |
| unit-inv | 1000 | 1/1000度単位。 |
| SHP grid cell-size | 8192 | Shapefile分割格子のセルサイズ。 |
| block-size | 1024 | WGSMap格納ブロックサイズ。 |

### tl_2025_us_cousub_WGS84-grid-16384-10000.wgsmapset.glc

#### サンプリング方式

| 項目 | 値 | 備考 |
| --- | --- | --- |
| sampling | MAX_AREA | セルと交差する面積が最大の区域を選ぶ。 |
| minimum rate | 0.01 | 全区域との交差面積合計がセル面積の1%以下なら背景値`0`。 |

#### WGSMapSet格納方式

| 項目 | 値 | 備考 |
| --- | --- | --- |
| palette / block format / 圧縮 | auto / all / lzss | WGSMap/3 + GI01をWGSMapSet/3へ格納。 |
| unit-inv | 10000 | 1/10000度単位。 |
| SHP grid cell-size | 16384 | Shapefile分割格子のセルサイズ。 |
| block-size | 1024 | WGSMap格納ブロックサイズ。 |

---

## 5. 備考・既知の制約

- 小島・狭い区域は、粗い格子では画素として選ばれない場合がある。辞書への収録は、全解像度でそのコードの画素が存在することを保証しない。
- 格子の解像度は原典の位置精度を表さず、第1章の海外地域の座標扱いも含め、測量やメートル単位の測地精度を保証しない。
- 名称は原典表記を保持するため、ASCII専用ではない。
- 区域コードはこの原典版・採用集合に対応する。異なる版との区域照合には原典GEOIDと、その版の境界・名称を確認する。
