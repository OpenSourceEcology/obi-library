# Sources

Files of the Open Building Institute (OBI), retrieved 2026-12-20 from three
public sources, preserved unchanged. A `/`, `:` or `"` in a Drive name is
written `_` in the file name here.

1. The aquaponic greenhouse of 2016, in the Google Drive folder "Aquaponic
   Greenhouse" (https://drive.google.com/drive/folders/0B0NG-lv1ELQvN3BiaTZHTGpTWFk),
   which the Open Source Ecology wiki page
   [Aquaponic Greenhouse v2016](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse_v2016)
   links as "Greenhouse Documentation - CAD in SweetHome3D + Build
   Instructionals". These files are at the top of this folder.
2. OBI's module library (https://www.openbuildinginstitute.org/library-modules/):
   the Drive folders linked from each module page, under `modules/`,
   `structures/` (whole buildings) and `catalogs/` (parts catalogues), each
   by OBI's folder names.
3. The 2015 Modular Greenhouse System, in the Drive folder "Modular Greenhouse
   System" (https://drive.google.com/drive/folders/0B0NG-lv1ELQvdV9zWVJxSzJjTGs),
   linked from the wiki page
   [Aquaponic Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse),
   under `modular-greenhouse-2015/` by its Drive folder names.

## 1. Aquaponic greenhouse, 2016

The plywood wall deck, which Google Drive would not export as PDF, is the
deck's PowerPoint export.

### Sweet Home 3D models

Drive folder `3D Models/modules` (id `11R8l5s8uQnFc5ATzXUGR_X67MD7eHT-Y`). Each
file holds a Java-serialized Sweet Home 3D `Home` (saved with Sweet Home 3D
5.2); the panels lie flat, as they are built.

| File | Drive id | SHA-256 | Used by |
| --- | --- | --- | --- |
| `Wall_Glazed_(4x8x6).sh3d` | `1LRO2QM2xONX0N1QQ33u50oDvRg0EaeEw` | `b95826a76e5fe535aefb191775aedd215ea02cf1016c0d78f0e59b568d218e24` | `glazed_wall_48`, `plywood_wall_48` |
| `Wall_Glazed_(3x8x6).sh3d` | `1-v29dZ0YoSqDr042itHiQOmxm75mbgEe` | `d56a3c3a389d4f75cc765fbf2cd0428dfbf3a811ea3ec6812ac38c3c882e7392` | `glazed_wall_39` |
| `Wall_Glazed_Vent_(4x8x6).sh3d` | `1bZg0MtDAIaf50UkIwoMPIHvgsi9u687W` | `cd3b557bc51264ca8df83abdf293c25fa2ad8bb2f780b804cd0f752045da7e36` | `glazed_vent_wall_48` |
| `Wall_ChickenDoor.sh3d` | `1pyCMWn9VqEpNsPqLclSv5nJm6UTry0aI` | `3169ed364ee7eb2aef057126321dfed60c341fd0103548b4f03eb784e8fd59bb` | `chicken_door_wall_48` |
| `Door_Frame_(4x8x6).sh3d` | `1u-ABbIZKSTKVc9B0kbbeKNAIEBOmOFh_` | `8ffa0538338b80d0f5ba0c3542ee92cb4a718324bbbef99c5fe24dd9477b6742` | `glazed_door_frame_48` |
| `Door_Glazed_(4x8x3.5).sh3d` | `1XvjAGAF85oYsEjMpN1Bb6ERWzOSSamf0` | `ad3a98789ad8556570873ca3016864f30e758b63694d3d31458e5e4000c86017` | `glazed_door_frame_48` (door leaf) |
| `Roof_Glazed_Vent_(4x16x8).sh3d` | `1-hpyx0u-VOkYJVA2tD4IcupkkWu8ExU9` | `c6b1527403ab99b957e3321c7774a7ad6186fe2764ffce3e0e8a0941719001ab` | `glazed_roof_vent_4x16` |

### Instruction decks

Google Slides decks in the Drive folder `Instructionals`, exported as PDF
(the plywood wall deck as PPTX).

| File | Drive name | Drive id | SHA-256 |
| --- | --- | --- | --- |
| `Wall Module - 48_ Glazed.pdf` | Wall Module - 48" Glazed | `1vdLGHO_Xv0f-t2BJIQ0rIHRE4QT6RzPtyOdcPBcGjuU` | `fb2f6d2f037042013c82148fe23dbc864dc063dbe0326ad62ed4fd395a0fbed2` |
| `Wall Module - 39_ Glazed.pdf` | Wall Module - 39" Glazed | `1aES5qXkAiNICJE2OMh77510RfNsr1LlNeoV_aQiFdpY` | `7778b3fb5a85be0c74fa3f0a6e813b22de10f1db532ea4d5a2f8407c096dc57e` |
| `Wall Module - Glazed w_ Vent.pdf` | Wall Module - Glazed w/ Vent | `1YMHGAy6txahKc6rqIkim0JobSVEIy98QUeEzy-6TjGE` | `7ed1b072ec03f6de3f605b41baa003e20d173048930dbfdf1a7943706daff07f` |
| `Wall Module - Plywood Wall.pptx` | Wall Module - Plywood Wall | `1c4wzuTXyO6lBE6yZBb14UAKGXwGzH60ZSkEW3RWRKuE` | `c72fd07fa221954373de95c33cb1fe7abbbbde14acda1bca8f2a19d300221ba3` |
| `Wall Module - Chicken Door.pdf` | Wall Module - Chicken Door | `1Px8XHCR6iibDNy442hLghLvRqoMxJAz4Ux8wvPU5Aw4` | `46909705924197c355ec5253a76beac9350e278855b63df5ab9eaa89eb66c7c7` |
| `Wall Module - Door Frame.pdf` | Wall Module - Door Frame | `1PD-snoOe4a2br0V4hQ9ZJqFBATp_Vejo5YMdAZRhlCg` | `12c08f701e7f7106ef65b191a7ad8a609f9ac596fd632031d8135a21eac2cfd8` |
| `Wall Module - Glazed Door.pdf` | Wall Module - Glazed Door | `1nXNrgiOrO-sI8pOC0ZiQsB-59TrqE-2MmlKwuOMOa1M` | `dfb4944f050f06f55e40ed04f90ac73795098b5d91630a78447ffd7cbd2e7d01` |
| `Glazed Roof w_ Vent.pdf` | Glazed Roof w/ Vent | `1sDDhjvZuq1sNlfod68fnotceSifh1MXAB99QsBMquTU` | `f687423c5f6eacabe1014b5fd63f20d6b3664d14664826d7b98fedd96d0fa3dc` |
| `Greenhouse Wall Assembly.pdf` | Greenhouse Wall Assembly | `1NEirH4FAb8nAUmE6Y8rGY4lxWFoCXqWikk2kmraITjg` | `98e7bb3f11f0200ab9e382a38450230efc29e7613feabb4be1ee338d7d082d77` |

## 2. OBI module library

On Drive each model is a zip holding one `.sh3d` file; the `.sh3d` is stored
here, and the Drive id and name are the zip's. The module folders also hold
OBJ exports of each model (48 zips, 2.1 MB in all) and the two
parts catalogues hold Sweet Home 3D furniture libraries (`Library.zip`, 0.33 MB);
those are not stored here. The Insulated Roof folders `3x12x6.5` and
`3x16x12` hold copies of the `4x12x6.5` and `4x16x12` models, and are listed
with them.

### Modules

| File | Drive id | Drive name | SHA-256 | Linked from | Used by |
| --- | --- | --- | --- | --- | --- |
| `Glazed Roof w_ Vent/4x16x9/Roof_Glazed_Vent_(4x16x9).sh3d` | `0B0NG-lv1ELQvR0o2UjdfTThjWEU` | `Roof_Glazed_Vent_(4x16x9).sh3d.zip` | `a0587751b621a170d08fe6b14ef30c0c6809939a8b162505dd97561e5cbb828f` | [roof-glazed-w-vent](https://www.openbuildinginstitute.org/portfolio/roof-glazed-w-vent/) | `glazed_roof_vent_4x16x9` |
| `Glazed Stem Wall/1x4x6.5/StemWall_Glazed_(1x4x6.5).sh3d` | `0B0NG-lv1ELQvYWh0eUliOFVPS2M` | `sh3d.zip` | `a2bfe712545fe693eb0c570bfda6c967ae0734463d2f885e1d1cf1a8ba085a1a` | [stem-wall-glazed](https://www.openbuildinginstitute.org/portfolio/stem-wall-glazed/) | `glazed_stem_wall_1x4x6_5` |
| `Glazed Stem Wall/2x4x6.5/StemWall_Glazed_(2x4x6.5).sh3d` | `0B0NG-lv1ELQvYU1RX3lldFFwUEk` | `sh3d.zip` | `e77386c3d573e9f9af7fba33e939d08934177655e82ebacf097ec48bd365befa` | [stem-wall-glazed](https://www.openbuildinginstitute.org/portfolio/stem-wall-glazed/) | `glazed_stem_wall_2x4x6_5` |
| `Glazed Wall w_ Vent/4x8x7.5/Wall_Glazed_Vent_(4x8x7.5).sh3d` | `0B0NG-lv1ELQvQWdmakNEX1VtMFU` | `Wall_Glazed_Vent_(4x8x7.5).sh3d.zip` | `73dd56623a5f45e30578262f8250af4e47fbc2a3c557f441bb0c35dc91239309` | [wall-glazed-w-vent](https://www.openbuildinginstitute.org/portfolio/wall-glazed-w-vent/) | `glazed_vent_wall_4x8x7_5` |
| `Insulated Roof/3x12x12/Roof_Insulated_Flat_(3x12x12).sh3d` | `0B0NG-lv1ELQvSUFFZlFnV25UbGM` | `Roof_Insulated_Flat_(3x12x12).sh3d.zip` | `e47f971680fa24383664ad8df58926c3b79af7fd2005daa09058c1c33e353cb6` | [roof-insulated](https://www.openbuildinginstitute.org/portfolio/roof-insulated/) | `insulated_roof_3x12x12` |
| `Insulated Roof/3x16x6.5/Roof_Insulated_Flat_(3x16x6.5).sh3d` | `0B0NG-lv1ELQvU19vZjlweDFyUE0` | `Roof_Insulated_Flat_(3x16x6.5).sh3d.zip` | `99c8f77b2afc2d49b8ba472f3d09ba18cd1f6f78c9c7cac900d483f2fe8787f2` | [roof-insulated](https://www.openbuildinginstitute.org/portfolio/roof-insulated/) | `insulated_roof_3x16x6_5` |
| `Insulated Roof/3x8x6.5/Roof_Insulated_Flat_(3x8x6.5).sh3d` | `0B0NG-lv1ELQvNlUxYW0zeFNiU28` | `Roof_Insulated_Flat_(3x8x6.5).sh3d.zip` | `9f41579c5e91bf04b083e387e78d481722c35a1e47f15369d9f6409fec24cfaf` | [roof-insulated](https://www.openbuildinginstitute.org/portfolio/roof-insulated/) | `insulated_roof_3x8x6_5` |
| `Insulated Roof/4x12x12/Roof_Insulated_Flat_(4x12x12).sh3d` | `0B0NG-lv1ELQvUHpXU3lSS1otTFk` | `Roof_Insulated_Flat_(4x12x12).sh3d.zip` | `e2846203982f7453c100f0002e3ce5fd66151f1c43319c6139dafedbe7fcc5d2` | [roof-insulated](https://www.openbuildinginstitute.org/portfolio/roof-insulated/) | `insulated_roof_4x12x12` |
| `Insulated Roof/4x12x6.5/Roof_Insulated_Flat_(4x12x6.5).sh3d` | `0B0NG-lv1ELQvY2tQbHkxeEtBanM` | `Roof_Insulated_Flat_(4x12x6.5).sh3d.zip` | `2955844128edb3b31986ff0e5ef8e7bf51c4ec5b9b2e0957e2b7468e882fe2dd` | [roof-insulated](https://www.openbuildinginstitute.org/portfolio/roof-insulated/) | `insulated_roof_4x12x6_5` |
| `Insulated Roof/4x16x12/Roof_Insulated_Flat_(4x16x12).sh3d` | `0B0NG-lv1ELQvaklwTzNFTWJJdmc` | `Roof_Insulated_Flat_(4x16x12).sh3d.zip` | `6091bbc48b0b46800e51847733241ced4459b6c7ec171b9e48ab462a8bd44a46` | [roof-insulated](https://www.openbuildinginstitute.org/portfolio/roof-insulated/) | `insulated_roof_4x16x12` |
| `Insulated Roof/4x16x6.5/Roof_Insulated_Flat_(4x16x6.5).sh3d` | `0B0NG-lv1ELQvSmhUMzdza25HbXc` | `Roof_Insulated_Flat_(4x16x6.5).sh3d.zip` | `1c29711b393b18983982232c0fa6dbb8b5b2130c0819e7f37c6f17457cb75fba` | [roof-insulated](https://www.openbuildinginstitute.org/portfolio/roof-insulated/) | `insulated_roof_4x16x6_5` |
| `Insulated Roof/4x8x6.5/Roof_Insulated_Flat_(4x8x6.5).sh3d` | `0B0NG-lv1ELQvSmpZRFFMVXRCazA` | `Roof_Insulated_Flat_(4x8x6.5).sh3d.zip` | `a8e721c523c7fd54119566da348dd22a60a4a48bf11a96c3ae968eb26eaeedfa` | [roof-insulated](https://www.openbuildinginstitute.org/portfolio/roof-insulated/) | `insulated_roof_4x8x6_5` |
| `Insulated Stem Wall/1x16x6.5/StemWall_Insulated_(1x16x6.5).sh3d` | `0B0NG-lv1ELQvcGprRW9XWno3SW8` | `StemWall_Insulated_(1x16x6.5).sh3d.zip` | `3d3819b9487beda0524c70d2418aba1683dc702ce91915e672801002ac045e05` | [stemwall](https://www.openbuildinginstitute.org/portfolio/stemwall/) | `insulated_stem_wall_1x16x6_5` |
| `Insulated Stem Wall/1x3x6.5/StemWall_Insulated_(1x3x6.5).sh3d` | `0B0NG-lv1ELQvM2pCZXc1emVuQ0U` | `sh3d.zip` | `e7831e63193f5ec65a6a27a8a62d0f0b84e216d0575172ff318276f5d0ec97e9` | [stemwall](https://www.openbuildinginstitute.org/portfolio/stemwall/) | `insulated_stem_wall_1x3x6_5` |
| `Insulated Stem Wall/1x4x6.5/StemWall_Insulated_(1x4x6.5).sh3d` | `0B0NG-lv1ELQvVXlRN0NDUW5oNEE` | `sh3d.zip` | `94360a20d242e39ea425d8089c7d9e58abbbd5cbfd4f50fca1277cff4826be7d` | [stemwall](https://www.openbuildinginstitute.org/portfolio/stemwall/) | `insulated_stem_wall_1x4x6_5` |
| `Insulated Stem Wall/2x3x6.5/StemWall_Insulated_(2x3x6.5).sh3d` | `0B0NG-lv1ELQvN3hkRXNFekdFU2c` | `sh3d.zip` | `462b937d3adcfd96a4d59a6e120351133978756e88e8765aff3101cb80fd22b6` | [stemwall](https://www.openbuildinginstitute.org/portfolio/stemwall/) | `insulated_stem_wall_2x3x6_5` |
| `Insulated Stem Wall/2x4x6.5/StemWall_Insulated_(2x4x6.5).sh3d` | `0B0NG-lv1ELQvWmdMSFJVMVFrOVk` | `sh3d.zip` | `7391c4617ae25af18cc93ac21797b620e8581c3e21181b6eb95125cc9a4d2036` | [stemwall](https://www.openbuildinginstitute.org/portfolio/stemwall/) | `insulated_stem_wall_2x4x6_5` |
| `Insulated Stem Wall/3x4x6.5/StemWall_Insulated_(3x4x6.5).sh3d` | `0B0NG-lv1ELQvRTZjZjVxemJoQ0U` | `StemWall_Insulated_(3x4x6.5).sh3d.zip` | `2cf429536b5270485a501c6a31be8309d6a000ca30d6040c280a6ef65b26fa8a` | [stemwall](https://www.openbuildinginstitute.org/portfolio/stemwall/) | `insulated_stem_wall_3x4x6_5` |
| `Insulated Stem Wall/4x4x6.5/StemWall_Insulated_(4x4x6.5).sh3d` | `1tS2UY0FROz3rHBHyz6xjPGm1zBYGZYG0` | `StemWall_Insulated_(4x4x6.5).sh3d.zip` | `b5f10c5475707afd934538b5436b3b3fbb811c7e54d821d5ea5fda51009d4366` | [stemwall](https://www.openbuildinginstitute.org/portfolio/stemwall/) | `insulated_stem_wall_4x4x6_5` |
| `Insulated Wall/1x8x4.5/Wall_Insulated_(1x8x4.5).sh3d` | `0B0NG-lv1ELQvU1pYaTN4Ti1iTkU` | `sh3d.zip` | `452e0084ab93a94e25bbd11d08bdb568d3dbf64e26888238856526146d7a10bd` | [wall-insulated-4ft](https://www.openbuildinginstitute.org/portfolio/wall-insulated-4ft/) | `insulated_wall_1x8x4_5` |
| `Insulated Wall/1x8x6.5/Wall_Insulated_(1x8x6.5).sh3d` | `0B0NG-lv1ELQvQm80Tkp5ckhSQjg` | `sh3d.zip` | `90c385b8781a1498fe1dc1939a77de9bc6a708579ea24720a38ece619f64010c` | [wall-insulated-4ft](https://www.openbuildinginstitute.org/portfolio/wall-insulated-4ft/) | `insulated_wall_1x8x6_5` |
| `Insulated Wall/2x8x4.5/Wall_Insulated_(2x8x4.5).sh3d` | `0B0NG-lv1ELQvX2VEUmFvNjVFWTg` | `sh3d.zip` | `ac1400d199e8699bf298a0ac1f57caa27ebf7f19b67c9651f42fb7797a7035a4` | [wall-insulated-4ft](https://www.openbuildinginstitute.org/portfolio/wall-insulated-4ft/) | `insulated_wall_2x8x4_5` |
| `Insulated Wall/2x8x6.5/Wall_Insulated_(2x8x6.5).sh3d` | `0B0NG-lv1ELQvRlJNLWhUMFpKUjA` | `sh3d.zip` | `621292b6a6485b0e7ec4d4b801e3c1abe78952c1d5c34780d5d10b0093f9dad7` | [wall-insulated-4ft](https://www.openbuildinginstitute.org/portfolio/wall-insulated-4ft/) | `insulated_wall_2x8x6_5` |
| `Insulated Wall/3x8x4.5/Wall_Insulated_(3x8x4.5).sh3d` | `0B0NG-lv1ELQvUXEyUmpMZGRqQTg` | `sh3d.zip` | `f53dc0f3ed71bf792e142b5e19e6c2321583cd724c9c1d73ea0846fa87c41b82` | [wall-insulated-4ft](https://www.openbuildinginstitute.org/portfolio/wall-insulated-4ft/) | `insulated_wall_3x8x4_5` |
| `Insulated Wall/3x8x6.5/Wall_Insulated_(3x8x6.5).sh3d` | `0B0NG-lv1ELQvTVZSZjRidGlkUTQ` | `sh3d.zip` | `10d124fa004cfd3588072aff5af29c4e83bc3a06ad74fd6753c20e80ba117676` | [wall-insulated-4ft](https://www.openbuildinginstitute.org/portfolio/wall-insulated-4ft/) | `insulated_wall_3x8x6_5` |
| `Insulated Wall/4x8x4.5/Wall_Insulated_(4x8x4.5).sh3d` | `0B0NG-lv1ELQvVFpuUEhPMG56MDQ` | `sh3d.zip` | `cf8d7d14491d8a5214f54ba0fe271f1c775987c7040777ab33019c44a187bf4d` | [wall-insulated-4ft](https://www.openbuildinginstitute.org/portfolio/wall-insulated-4ft/) | `insulated_wall_4x8x4_5` |
| `Insulated Wall/4x8x6.5/Wall_Insulated_(4x8x6.5).sh3d` | `0B0NG-lv1ELQvQTB2VU1KQVJGM3c` | `sh3d.zip` | `3d0d76c7aa387629229e6ab40a73a9936c34d6e00e6280adda81310ec94f4edf` | [wall-insulated-4ft](https://www.openbuildinginstitute.org/portfolio/wall-insulated-4ft/) | `insulated_wall_4x8x6_5` |
| `Multipurpose Deck/4x7/Deck_(4x7).sh3d` | `0B0NG-lv1ELQvczZuSmplOExIc2c` | `Deck_(4x7).sh3d.zip` | `d444c083a6fb627e200191fec1827bf9c02d99edca0a165edf4a0da9c7d4b6d7` | [multipurpose-deck](https://www.openbuildinginstitute.org/portfolio/multipurpose-deck/) | `multipurpose_deck_4x7_boards`, `multipurpose_deck_4x7_plywood` |
| `Multipurpose Deck/4x8/Deck_(4x8).sh3d` | `0B0NG-lv1ELQvQ3pvWlVUTlQ4ejA` | `Deck_(4x8).sh3d.zip` | `3cfb11be174d96279eac00161813379ecb8957e43460a76ca9df793a6517c963` | [multipurpose-deck](https://www.openbuildinginstitute.org/portfolio/multipurpose-deck/) | `multipurpose_deck_4x8_boards`, `multipurpose_deck_4x8_plywood` |
| `4x8x6.5/Window_(4x8x6.5).sh3d` | `0B0NG-lv1ELQvSFlUd1NUaDM2M1k` | `sh3d.zip` | `dee15c8b6ac20d507e1e2da32ed82a1409fe4055fc8becb0afae55ca5b7095ed` | [wall-glazed-4ft](https://www.openbuildinginstitute.org/portfolio/wall-glazed-4ft/) | `window_wall_4x8x6_5` |
| `Coat Hanger w_ Shelf/CoatHanger w_ Shelf.sh3d` | `0B0NG-lv1ELQvcTVyMzdwMGNrQnc` | `Coat Hanger Shelf.zip` | `dcbd478b980771f86c4c5c81cf6646cdcd7e64a55357f1092a6bfe2ffe1dc937` | [coat-hanger-w-shelf](https://www.openbuildinginstitute.org/portfolio/coat-hanger-w-shelf/) | `coat_hanger_shelf` |
| `Glazed Door/Door/Door_Glazed_(4x8x3.5).sh3d` | `0B0NG-lv1ELQvZWZSNWJlb1VvRFE` | `sh3d.zip` | `cb64226a1eb99aff3f8991c6e187a7b19c2bfce0b0ecff6aa70563cc0dd11676` | [door-frame](https://www.openbuildinginstitute.org/portfolio/door-frame/) | `glazed_door_4x8x6_5` |
| `Glazed Door/Frame/Door_Glazed_Assembly_(4x8x6.5).sh3d` | `0B0NG-lv1ELQvOGY3SFZOdWg3Sjg` | `sh3d.zip` | `21daf8576f40e975f2db046a4e0c1256931aa0efbf690920d23198513cec52be` | [door-frame](https://www.openbuildinginstitute.org/portfolio/door-frame/) | `glazed_door_4x8x6_5` |
| `Insulated Roof/3x12x6.5/Roof_Insulated_Flat_(4x12x6.5).sh3d` | `0B0NG-lv1ELQvY2U3WVN2ZnVKRk0` | `Roof_Insulated_Flat_(4x12x6.5).sh3d.zip` | `2955844128edb3b31986ff0e5ef8e7bf51c4ec5b9b2e0957e2b7468e882fe2dd` | [roof-insulated](https://www.openbuildinginstitute.org/portfolio/roof-insulated/) | same file as `Insulated Roof/4x12x6.5/Roof_Insulated_Flat_(4x12x6.5).sh3d` |
| `Insulated Roof/3x16x12/Roof_Insulated_Flat_(4x16x12).sh3d` | `0B0NG-lv1ELQvaWYtNFFaUUNGTEU` | `Roof_Insulated_Flat_(4x16x12).sh3d.zip` | `6091bbc48b0b46800e51847733241ced4459b6c7ec171b9e48ab462a8bd44a46` | [roof-insulated](https://www.openbuildinginstitute.org/portfolio/roof-insulated/) | same file as `Insulated Roof/4x16x12/Roof_Insulated_Flat_(4x16x12).sh3d` |
| `Loft Steps w_ Storage/LoftSteps_w_Storage.sh3d` | `0B0NG-lv1ELQvNWtUd0xFT08yTkU` | `LoftStepsStorage.zip` | `008bb3d9a9c76dfc4db2becae222c31c28162a51011cc1ddbc8c37f69404ec9f` | [loft-steps-w-storage](https://www.openbuildinginstitute.org/portfolio/loft-steps-w-storage/) | `loft_steps_storage` |
| `Multipurpose Loft/Loft_7x8.sh3d` | `0B0NG-lv1ELQvMWUtbDliV0d0eFU` | `Loft_7x8.sh3d.zip` | `f1e6849d2831c2b1bbbd23dc090f83335de88f34dfe5711ebc6d778f693be2a8` | [loft](https://www.openbuildinginstitute.org/portfolio/loft/) | `loft_canopy_7x8`, `loft_wall`, `multipurpose_loft_7x8` |
| `Multipurpose Loft/Loft_8x8.sh3d` | `0B0NG-lv1ELQva1dMWVdyRjRMREk` | `Loft_8x8.sh3d.zip` | `3a5bf217804a21b5f15b33a986da221e569316a9c24611774654a52209b02ff3` | [loft](https://www.openbuildinginstitute.org/portfolio/loft/) | `loft_canopy_8x8`, `multipurpose_loft_8x8` |
| `Seat w_ Storage/Seat_w_Storage.sh3d` | `0B0NG-lv1ELQvbmZnVFI0OXB3Mk0` | `Seat_Storage.zip` | `d5b1109295bd7619bb20d05e361e7af3923eb7c9906abac41c5403c576e0dafb` | [seat-w-storage](https://www.openbuildinginstitute.org/portfolio/seat-w-storage/) | `seat_storage` |
| `Wood Table/WoodTable_(30x50x29).sh3d` | `0B0NG-lv1ELQvdzhFTC1GNHVjUVU` | `WoodTable_(30x50x29).sh3d.zip` | `d1cb316c2c6df5a3afe51982de915ef054bd108e94dc5b1810117a29b7094140` | [wood-table](https://www.openbuildinginstitute.org/portfolio/wood-table/) | `wood_table_30x50` |

### Whole buildings

| File | Drive id | Drive name | SHA-256 | Linked from | Used by |
| --- | --- | --- | --- | --- | --- |
| `Greenhouse 12x16/Greenhouse_12x16.sh3d` | `0B0NG-lv1ELQvV0tOcUhITDNxMFU` | `Greenhouse_12x16.sh3d.zip` | `e6827e1db344c7b31b33a48226b9a754a0278140551b78635dcdc333619c2813` | [greenhouse-180-sf](https://www.openbuildinginstitute.org/portfolio/greenhouse-180-sf/) |  |
| `Seed Home 16x20/Seed-Home_16x20_v2.sh3d` | `0B0NG-lv1ELQvWkJNZUxYdXVjUGM` | `Seed-Home_16x20_v2.sh3d.zip` | `3441c035dd2fd3af263434abf6d31ab9ea789702a144df731479f0dccb5b21ef` | [seed-home-300-sf](https://www.openbuildinginstitute.org/portfolio/seed-home-300-sf/) |  |
| `Studio 16x16/Studio_16x16.sh3d` | `0B0NG-lv1ELQvc2xlTmhhLWxWSXM` | `Studio_16x16.sh3d.zip` | `7e6e98d783cbba5449704e69451cb01f04d546be9445ba8e80465d35e731ebe6` | [studio-12x16](https://www.openbuildinginstitute.org/portfolio/studio-12x16/) |  |

### Parts catalogues

| File | Drive id | Drive name | SHA-256 | Linked from | Used by |
| --- | --- | --- | --- | --- | --- |
| `Lumber _ Boards/Lumber & Boards.sh3d` | `0B0NG-lv1ELQvVlNNMUZtREVoSDQ` | `Lumber & Boards.sh3d.zip` | `6b915447d9a5daa792b567e205db2a4766d5bda0a190ec542c490839eb5fe6ea` | [lumber-boards](https://www.openbuildinginstitute.org/portfolio/lumber-boards/) |  |
| `Panels/Panels.sh3d` | `0B0NG-lv1ELQvODh4ZVVWS1h1czA` | `Panels.sh3d.zip` | `ee1562e50cf58c7925fbb70942cfb0ce2aca089f276ad3650f2d21066ca4a970` | [panels](https://www.openbuildinginstitute.org/portfolio/panels/) |  |
| `Panels/Panels.sh3d` | `1-Xgm469I6KcSk_KtgHdt2h_pjiwDw-Mk` |  | `ee1562e50cf58c7925fbb70942cfb0ce2aca089f276ad3650f2d21066ca4a970` | [panels](https://www.openbuildinginstitute.org/portfolio/panels/) | same file, also on Drive unzipped |

## 3. Modular Greenhouse System, 2015

Google Docs in the folder are stored as their PDF export and spreadsheets as
XLSX. `GH_infographic.sh3d.zip` (61.4 MB on Drive, a single model of 246 MB
unzipped) is not stored here.

| File | Drive id | Drive name | SHA-256 | Linked from | Used by |
| --- | --- | --- | --- | --- | --- |
| `FeF Install/Dev Doc_ FeF Attached Greenhouse.pdf` | `17bagVTjf-q0LRGD49rmKVxaJNOHbUACmiK1jiXMRNVg` |  | `46a802ed973559df5feea8b8e2e09920a27ca2b3c6cb2f1d65722fb0aae8566b` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/Assembly Process Details - MGS 1.pdf` | `1NI49JzPAK2uGzkyFtW1zHyVSE_gATdzEcaV8Ol6TEc0` |  | `8f470e844503cc2166a962d3d074d4b35ea496e17660a12078c0e6711d06be2e` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF 1-Page Instructions/FeF Roof 1-Page Instructional.pdf` | `1-Df8YoiIKS5-P99reZE-7JMw8LFhLqd09KjXRWjlJjU` |  | `8d4917424788eab3ca26ad243b85a95cf6e373be5ac987d784279fdcf969e0cd` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Door Frame/BoM_ FeF Door Frame.xlsx` | `1GtsmJREAadZTHdjBtHuPrlBmuWgQmDuFei4WHLLKfyU` |  | `c3cbc2ce6d0e90f1022533c99bb2dd466b86710e4dca0a8d476379016c2523da` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Door Frame/FeF_ Module_ Door Frame.pdf` | `1iBafXmmKzyz4b8nHtTgYm_HvbQB8Y-B8as2sZFPhe6U` |  | `1315a7f529071bbf3529fdd213319331979843065857fb0203ac49297e36bddf` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Door Frame/FeF_Door_Frame.sh3d` | `0B0NG-lv1ELQvUlR4eEdkVFlSMFk` |  | `df245d504d41748db86440c32d90d8a4cf9dd2b7fc8eef744fd9f26941955bb0` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Fixed Window/FeF_ Module_ Fixed Window.pdf` | `1jusjxTkrVgx_iy46rnlsmd0ykfF2kZ_aw7nIhDUPWIg` |  | `47aadc07e04a2f10a3c452c2cf3ae25aeb4527a885528d5f954641f63d2af808` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Fixed Window/FeF_Window_Fixed.sh3d` | `0B0NG-lv1ELQvRkhPcDItSFZoeWs` |  | `40f6148b6f110f2e723a9d63801db13a30944b58e41d6ece7bedfb81275354a8` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Glazed Wall/FeF_ Module_ Glazed Wall.pdf` | `1wpMNMkRZNvjBHMxb_VHjWrRjidaxgHUdgkgXhzqxYxU` |  | `7862cb21b4d7f4b274cb96d52239243c07c1dd4880cc3d0ceb403cf554833ca9` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Glazed Wall/FeF_Wall_Glazed.sh3d` | `0B0NG-lv1ELQvYURMN2xIaDdzV2M` |  | `5366dd4ae834351bbd8e96ecb311e0c18fab58b16d29973a1cf34bb3885d38d7` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Wall Glazed w_Sliding Vent/FeF_ Module_ Glazed Wall w_Sliding Vent.pdf` | `1gJ99JOO-j-jZ5MAhV2EnEbj4ZB1mVX8obU3LD0Kfq6M` |  | `6f47a9e9433bd0d6bd4d91b2d6cbac4e8c7c90f9a2e697528c69f46cb0ab5077` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Wall Glazed w_Sliding Vent/FeF_Wall_Glazed_Vent.sh3d` | `0B0NG-lv1ELQvUVZrcXlLLXFkeG8` |  | `18beb48f4f6578c6efaaaabfd0ed6ad774df4e9463c3f426d9b8845d5ea774a0` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Wall w_Chicken Door/CAD/FeF_Wall_ChickenDoor.sh3d` | `0B0NG-lv1ELQvTDlLSko4Y2ZsS2s` |  | `4b5e90a0fe850d9b20e71b231301c37ea2d645dc1a6122eec885f4e558a86161` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Wall w_Chicken Door/Cheat Sheet_ FeF Wall w_Chicken Door.pdf` | `1xiAqC1eOO28xmV3OaQsWHZWkB_LrnhjfGYY1yq3uOVQ` |  | `50df5ee96436a05e761aabe97bc044a2df9a8131ad1fad4af8f83cf0ad882da7` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Wall w_Chicken Door/FeF_ Module_ Wall w_Chicken Door.pdf` | `1qv1UbUCSRIZtI7NUa6rptd-92NsBPzCVQoo4Ko2jk8s` |  | `b08a787e53140fa2ff76e490aa277eed5410d51bdecbaed6c10f8c8f5925274d` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Wall/FeF_ Module_ Wall.pdf` | `1aE_ekyQu34ci95mTpUgw-pLKrvnuVWfNvY6X-bvJO9w` |  | `a70f86f1e1dae1bd350c373bead6cc71a8111f0e6bef4ea7b4efcc1b1b665c33` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/FeF Wall/FeF_Wall.sh3d` | `0B0NG-lv1ELQvd1dxckVTTG9zV1k` |  | `a23eae65a212934403b7ff9fa14ff8b3773e4a15140fb54914e44018b9785d86` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/MGS Door_ Glazed/BoM_ MGS Door_ Glazed.xlsx` | `1yi7r041Sy8K-mhPaFmB6yyElaYLPxyxfhKfBgyWKsHk` |  | `6bfd43b909906e543554cfc4726e0430b3f95166d0896d583b0f2d4da76d32fa` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/MGS Door_ Glazed/MGS Door_ Glazed.pdf` | `10ZDoo_Bkus-V3wSGXOTrM6hxI9Xaq9u3fnX6CwP3TyE` |  | `ce0052b5b970408534a117cd0e9a573eda2a026d0e2fe997d7d45e20d7067333` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/MGS Roof_ Glazed w_Sliding Window/CAD/MGS_Roof_Glazed_SlidingVent.sh3d` | `0B0NG-lv1ELQvekRrRkdqLURwSmc` |  | `4959ba7619caa33c2a16830d0436cde7f87d118e1393deb1e4a8f543be493245` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/MGS Roof_ Glazed w_Sliding Window/MGS Roof_ Glazed w_Sliding Vent.pdf` | `1UOiFc5nYhEdpIIoEGwycpNEHEOS3_3b79zhx3Ivv2l4` |  | `985e43e40197d92b2c37fd3447ee5f869d428ee97d173c281a1bf24141b4c325` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/MGS Wall_ Glazed Edge/SH3D/GH_Wall_Glazed_Edge_A.sh3d` | `0B0NG-lv1ELQvWlRBRDhESk56Yms` |  | `f1915edaeda96905561c7ed1b116b35ae2a05880e39b3d5d73fcd3a31db7be9e` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) | `glazed_edge_wall_a_48` |
| `FeF Install/FeF Modules/MGS Wall_ Glazed Edge/SH3D/GH_Wall_Glazed_Edge_B.sh3d` | `0B0NG-lv1ELQvUkd0V284VlFfdms` |  | `8da70ba8e7369efc1cbb6adddbbf0dca2dc75c9aecba91abeafd6010e4c3ba9e` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) | `glazed_edge_wall_b_48` |
| `FeF Install/FeF Modules/MGS Wall_ Glazed w_ Sliding Vent/SW3D/GH_Wall_Glazed_SlidingVent.sh3d` | `0B0NG-lv1ELQvc3FXWFNna290VDQ` |  | `b2af3f7cfcddd9b8db12aeaca9d2d529c3005eb8ab9f0a7ffce9fa395ea8cd6d` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/MGS Wall_ Glazed/SW3D/GH_Wall_Glazed.sh3d` | `0B0NG-lv1ELQvUGcteDhfRDNZbjg` |  | `27c5db7973cc454d80d25ce299a21a1dd6ccb3ff2ad579555d2e18111a4cdd85` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/MGS_ Hydronic Heating Module.pdf` | `14p_xa1iSIphtYPcxWr3br5rPQrkSFBrnAR-EmwNVQPQ` |  | `b6d7185f7e000c698105bb7d729c8c6e10d90a5c07f7e3d01db0981d8897f2b7` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/MGS_ Plumbing Module.pdf` | `1_41j8C3_Ap0ckYixgeRoq64Lw45wyfm_wQfC5eChGbQ` |  | `149f955d35708db46efd861734e94c24293ad2b8d2da3ef51e0103af8fd1a2a0` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF Modules/MHS Wall/SW3D/H_Wall.sh3d` | `0B0NG-lv1ELQvWnpZR3hqUVRXMzQ` |  | `fdd8c7aac9a4705d7756745393e60e60bced33297c10a5f16a1fecbf2f7f5714` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/FeF_ Wall Module Install Instructions.pdf` | `1KxCLCzjSa09GVEFnQm2krHxCWodSzqZ36fw3xyj4t-0` |  | `c9877b613fa3e6de88eceb5c3b26ba0a20aeefbcd8224a6cb1acfd9a7caf5dd2` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/GH_BasePlan.sh3d` | `0B0NG-lv1ELQvNDU5b09CUWRad2s` |  | `717b250949078677e9e693a24d4b7a0dfa17a6c45d3bb89d061d43fc11d58b9d` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/Greenhouse Deck Layout.pdf` | `1HonK7GgMBHC2e88VaBbo8wJwzOApA8NuJqbMxUcCpbg` |  | `be2e445a93e56a11b969324dc90e887539ecd1ac2faa25c429b3443512df206e` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/Handbook_ FeF Attached Greenhouse.pdf` | `1WNTNPwqI0Yh23xxwqqXR-tj6EwDM9goUl2ytVj7zuV4` |  | `3a8f1fd1c9644d86f18cafda134fc9004d7db790b0bbc856fe569fd60731804a` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/Promotional Materials/Aquaponics Flyer v1-1.pdf` | `1fwDYNPv-zRCTc5lWgdQ-3MllhZxI52V5FXKktRl59kI` |  | `94bb89a79c214024d1f317e4ad460753ac1ad5a91cee1626995a010cbaa5bb59` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `FeF Install/Promotional Materials/Infographic.jpg` | `0B0NG-lv1ELQvRUhHQmYtRDM5aE0` |  | `171c26ca68cd94a0b1cf6d1f763345bfe8cc6bbae674e614a2464b102a7181c4` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `Functional Modules/MGS Chicken House/MGS_ChickenHouse.sh3d` | `0B0NG-lv1ELQvNnNtbEJvR1YyZUk` |  | `9c31269e96a06b4510c9895c47e9d7215b1cd5e584233fe8063e72aa754eebe1` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `Functional Modules/MGS Chicken House/Sub-Modules/MGS_ChickenHouse_Door.sh3d` | `0B0NG-lv1ELQvUGNpLW5QMDg4MjA` |  | `cd42282258262a8dc48ecfd2a0158132baacc6510b6ccfe76f8dc6d0c33de82d` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `Functional Modules/MGS Chicken House/Sub-Modules/MGS_ChickenHouse_Floor.sh3d` | `0B0NG-lv1ELQva3hHa2Y4dGlsSWs` |  | `167794cb13a9885d029c51965a172a40652f59ad84c832fba69587e1fbc5cb27` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `Functional Modules/MGS Chicken House/Sub-Modules/MGS_ChickenHouse_NestingBox.sh3d` | `0B0NG-lv1ELQvS2RaUmZnSXJmWEk` |  | `c7868ebc020926cd00cb90a003e9764d524373e53e407f0e3628f69049dcc817` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `MGS_ Directory.pdf` | `1RX7wCsjMkCkgdpGxnxRsEYFZ2L4tm6XuprwE6hCjCzs` |  | `611ab0c3a60ec3d17997e7e53947332227a24ceae729df1e19e388dc1240e375` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `Structural Modules/Work-In-Progress/Dev_ Greenhouse Structural Components.pdf` | `1kV2wHR0nzZMBqlv4TyfrwRwm2u23SytFPZf79SeF624` |  | `05bd3c9f787a6a31f00dc4c4c1112614039a8acdfb623407197b85e591e08e54` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `Structural Modules/Work-In-Progress/MGS_ Chicken Coop + Vermicompost Module_ Overview.pdf` | `1LZEzSte18EJpvYRIIXBpPeOUQk1vdrZbs2wJF3sxw7w` |  | `c68e9da94f8a30306f7277f8f4d6f6cb59091156d71fae4d61b7e092538e18db` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `Structural Modules/Work-In-Progress/MGS_ Door Modules_ Overview.pdf` | `1zzdJZ8hgzCVhTZRIDnSDQezNRvKQTmF2IJrJ5hOP9ZY` |  | `738a04005707a146fa133678657ff523a6b213f46c154e5d7dcd6025b999495b` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `Structural Modules/Work-In-Progress/MGS_ Wall Modules_ Overview.pdf` | `145mq9IVMucqRwY_gKA46d3SjRjMhlN4-U5zJpTQmex0` |  | `c223a6aa3b98196d62760f8b4c51aaf07058328addba7b1f522b3f6a1e7b77d6` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `Structural Modules/Work-In-Progress/Rabbit Hutch.pdf` | `1K_wGLcfmM48XXpB1v4WNe8AnRLQSXJUK2JJP_Koj7xw` |  | `39d0a109fc189f74228707f7527758acb645a8e75dff79ac76bcb5b75460db94` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `Structural Modules/Work-In-Progress/Roof Modules.pdf` | `1lgG15sV8BZ7ArIUlKb6WLGVPUtXmmE9oa3ASqtuvtXE` |  | `8f0b2a376c5bfbeab01caa3aa7ea1f602b6fd40d5440f5f7032d0daf094069c3` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `Structures/GH_16x16.sh3d` | `0B0NG-lv1ELQvd0kwNXJVZWxKbVU` |  | `fe98dd06479406d09f8970596df57c86aff7151511e577fa972d21dbd8fab0f0` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |
| `Structures/GH_16x16_w_InteriorWall.sh3d` | `0B0NG-lv1ELQveUpwSjFQTW5feU0` |  | `8b40d76363bb230cd4ab0977533412429b956e3763da0e565f84a8b47817bdea` | [Aquaponic_Greenhouse](https://wiki.opensourceecology.org/wiki/Aquaponic_Greenhouse) |  |

## Checking

Check the files against these lists with:

```bash
cd upstream/obi-2026-12-20 && find . -type f ! -name SOURCES.md -print0 | xargs -0 shasum -a 256
```
