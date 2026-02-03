import pandas as pd
import json

data = [
    {
        "herb_cn_name": "\u77ee\u5730\u8336",
        "herb_pinyin": "Aidicha",
        "herb_en_name": "Ardisiae Japonicae Herba",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u827e\u53f6",
        "herb_pinyin": "Aiye",
        "herb_en_name": "Folium Artemisiae Argyi",
        "child_cn_name": "\u6e29\u7ecf\u6b62\u8840\u836f",
        "child_en_name": "Channel-Warming Hemostatic"
    }, {
        "herb_cn_name": "\u5b89\u606f\u9999",
        "herb_pinyin": "Anxixiang",
        "herb_en_name": "Benzoinum",
        "child_cn_name": "\u5f00\u7a8d\u836f",
        "child_en_name": "Resuscitative Stimulant; Resuscitative Medicinal"
    }, {
        "herb_cn_name": "\u516b\u89d2\u8334\u9999",
        "herb_pinyin": "Bajiaohuixiang",
        "herb_en_name": "Anisi Stellati Fructus",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u516b\u89d2\u83b2",
        "herb_pinyin": "Bajiaolian",
        "herb_en_name": "Dysosmae Verspiellis Rhixoma Et Radix",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5df4\u8c46",
        "herb_pinyin": "Badou",
        "herb_en_name": "Crotonis Fructus",
        "child_cn_name": "\u653b\u4e0b\u836f",
        "child_en_name": "Offensive Purgative Medicinal"
    }, {
        "herb_cn_name": "\u5df4\u621f\u5929",
        "herb_pinyin": "Bajitian",
        "herb_en_name": "Morindae Officinalis Radix",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u83dd\u845c",
        "herb_pinyin": "Baqia",
        "herb_en_name": "Smilax China",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u767d\u6241\u8c46",
        "herb_pinyin": "Baibiandou",
        "herb_en_name": "Lablab Semen Album",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u767d\u9644\u5b50",
        "herb_pinyin": "Baifuzi",
        "herb_en_name": "Typhonii Rhizoma",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u767d\u679c",
        "herb_pinyin": "Baiguo",
        "herb_en_name": "Ginkgo Semen",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u767d\u82b1\u83dc\u5b50",
        "herb_pinyin": "Baihuacaizi",
        "herb_en_name": "Semen Cleomis",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u767d\u82b1\u86c7\u820c\u8349",
        "herb_pinyin": "Baihuasheshecao",
        "herb_en_name": "Hedyotis Diffusae Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u767d\u53ca",
        "herb_pinyin": "Baiji",
        "herb_en_name": "Bletilla Striata (Thunb.Ex A.Murray)Rchb.F.",
        "child_cn_name": "\u6536\u655b\u6b62\u8840\u836f",
        "child_en_name": "Astringent Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u767d\u8539",
        "herb_pinyin": "Bailian",
        "herb_en_name": "Ampelopsis Japonica",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u767d\u6bdb\u85e4",
        "herb_pinyin": "Baimaoteng",
        "herb_en_name": "Herba Solani Lyrati",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u767d\u6bdb\u590f\u67af\u8349",
        "herb_pinyin": "Baimaoxiakucao",
        "herb_en_name": "Ajugae Decumbentis Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u767d\u8305\u6839",
        "herb_pinyin": "Baimaogen",
        "herb_en_name": "Imperatae Rhizoma",
        "child_cn_name": "\u51c9\u8840\u6b62\u8840\u836f",
        "child_en_name": "Blood-Cooling Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u767d\u524d",
        "herb_pinyin": "Baiqian",
        "herb_en_name": "Cynanchistauntonii Rhizoma Et Radix",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u767d\u5c48\u83dc",
        "herb_pinyin": "Baiqucai",
        "herb_en_name": "Chelidonii Herba",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u767d\u828d",
        "herb_pinyin": "Baishao",
        "herb_en_name": "Paeoniae Radix Alba",
        "child_cn_name": "\u8865\u8840\u836f",
        "child_en_name": "Blood-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u767d\u672f",
        "herb_pinyin": "Baizhu",
        "herb_en_name": "Atractylodes Macrocephala Koidz.",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u767d\u5934\u7fc1",
        "herb_pinyin": "Baitouweng",
        "herb_en_name": "Pulsatilliae Radix",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u767d\u8587",
        "herb_pinyin": "Baiwei",
        "herb_en_name": "Radix Cynanchi",
        "child_cn_name": "\u6e05\u865a\u70ed\u836f",
        "child_en_name": "Asthenic Heat Dispelling Drugs"
    }, {
        "herb_cn_name": "\u767d\u9c9c\u76ae",
        "herb_pinyin": "Baixianpi",
        "herb_en_name": "Dictamni Cortex",
        "child_cn_name": "\u6e05\u70ed\u71e5\u6e7f\u836f",
        "child_en_name": "Heat-Clearing And Dampnessdrying Medicinal"
    }, {
        "herb_cn_name": "\u767d\u836f\u5b50",
        "herb_pinyin": "Baiyaozi",
        "herb_en_name": "Radix Stephaniae Cepharanthae.",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u767d\u82b7",
        "herb_pinyin": "Baizhi",
        "herb_en_name": "A. Dahurica (Fisch.) Benth. Et Hook",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u767e\u90e8",
        "herb_pinyin": "Baibu",
        "herb_en_name": "Stemonae Radix",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u767e\u5408",
        "herb_pinyin": "Baihe",
        "herb_en_name": "Lilii Bulbus",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u67cf\u5b50\u4ec1",
        "herb_pinyin": "Baiziren",
        "herb_en_name": "Platycladi Semen",
        "child_cn_name": "\u5b89\u795e\u836f",
        "child_en_name": "Tranguilizing Medicinal"
    }, {
        "herb_cn_name": "\u8d25\u9171\u8349",
        "herb_pinyin": "Baijiangcao",
        "herb_en_name": "Herba Patriniae",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u6591\u8765",
        "herb_pinyin": "Banmao",
        "herb_en_name": "Mylabris",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u677f\u84dd\u6839",
        "herb_pinyin": "Banlangen",
        "herb_en_name": "Isatidis Radix",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u534a\u8fb9\u83b2",
        "herb_pinyin": "Banbianlian",
        "herb_en_name": "Lobeliae Chinensis Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u534a\u590f",
        "herb_pinyin": "Banxia",
        "herb_en_name": "Arum Ternatum Thunb.",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u534a\u679d\u83b2",
        "herb_pinyin": "Banzhilian",
        "herb_en_name": "Scutellariae Barbatae Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u8584\u8377",
        "herb_pinyin": "Bohe",
        "herb_en_name": "Menthae Herba",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u5317\u8c46\u6839",
        "herb_pinyin": "Beidougen",
        "herb_en_name": "Menispermi Rhizoma",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5317\u5218\u5bc4\u5974",
        "herb_pinyin": "Beiliujinu",
        "herb_en_name": "Siphonostegiae Herba",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u5317\u6c99\u53c2",
        "herb_pinyin": "Beishashen",
        "herb_en_name": "Glehniae Radix",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u5317\u4e94\u5473\u5b50",
        "herb_pinyin": "Beiwuweizi",
        "herb_en_name": "Schisandrae Chinensis Fructus",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u835c\u8307",
        "herb_pinyin": "Biba",
        "herb_en_name": "Piperis Longi Fructus",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u835c\u6f84\u8304",
        "herb_pinyin": "Bichengqie",
        "herb_en_name": "Litseae Fructus",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u84d6\u9ebb\u5b50",
        "herb_pinyin": "Bimazie",
        "herb_en_name": "Ricini Semen",
        "child_cn_name": "\u62d4\u6bd2\u5316\u8150\u751f\u808c\u836f",
        "child_en_name": "External Medicinal (Draw Out Toxin, Resolve Putridity)"
    }, {
        "herb_cn_name": "\u8439\u84c4",
        "herb_pinyin": "Bianxu",
        "herb_en_name": "Polygoni Avicularis Herba",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u6241\u8c46\u82b1",
        "herb_pinyin": "Biandouhua",
        "herb_en_name": "Dolichos Lablab L",
        "child_cn_name": "\u5316\u6e7f\u836f",
        "child_en_name": "Dampness Removing Drugs"
    }, {
        "herb_cn_name": "\u69df\u6994",
        "herb_pinyin": "Binglang",
        "herb_en_name": "Arecae Semen",
        "child_cn_name": "\u9a71\u866b\u836f",
        "child_en_name": "Antiparasitic Drugs"
    }, {
        "herb_cn_name": "\u51b0\u7247",
        "herb_pinyin": "Bingpian",
        "herb_en_name": "Borneolum Syntheticum",
        "child_cn_name": "\u5f00\u7a8d\u836f",
        "child_en_name": "Resuscitative Stimulant; Resuscitative Medicinal"
    }, {
        "herb_cn_name": "\u5e03\u6e23\u53f6",
        "herb_pinyin": "Buzhaye",
        "herb_en_name": "Microctis Folium",
        "child_cn_name": "\u62d4\u6bd2\u5316\u8150\u751f\u808c\u836f",
        "child_en_name": "External Medicinal (Draw Out Toxin, Resolve Putridity)"
    }, {
        "herb_cn_name": "\u8695\u6c99",
        "herb_pinyin": "Cansha",
        "herb_en_name": "Bombyx Mori L.",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u82cd\u8033\u5b50",
        "herb_pinyin": "Cangerzi",
        "herb_en_name": "Xanthii Fructus",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u82cd\u672f",
        "herb_pinyin": "Cangzhu",
        "herb_en_name": "Atractylodes Lancea (Thunb.)Dc.",
        "child_cn_name": "\u5316\u6e7f\u836f",
        "child_en_name": "Dampness Removing Drugs"
    }, {
        "herb_cn_name": "\u8349\u82c1\u84c9",
        "herb_pinyin": "Caocongrong",
        "herb_en_name": "Boschniakia Rossica Herba",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u8349\u679c",
        "herb_pinyin": "Caoguo",
        "herb_en_name": "Amomum Tsao-Ko Crevostet",
        "child_cn_name": "\u5316\u6e7f\u836f",
        "child_en_name": "Dampness Removing Drugs"
    }, {
        "herb_cn_name": "\u8349\u4e4c",
        "herb_pinyin": "Caowu",
        "herb_en_name": "Aconitum Kusnezoffii Reichb",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u8349\u4e4c\u53f6",
        "herb_pinyin": "Caowuye",
        "herb_en_name": "Radix Aconiti Kusnezoffii",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u4fa7\u67cf\u53f6",
        "herb_pinyin": "Cebaiye",
        "herb_en_name": "Platycladi Cacumen",
        "child_cn_name": "\u51c9\u8840\u6b62\u8840\u836f",
        "child_en_name": "Blood-Cooling Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u67f4\u80e1",
        "herb_pinyin": "Chaihu",
        "herb_en_name": "Radix Bupleuri",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u8749\u8715",
        "herb_pinyin": "Chantui",
        "herb_en_name": "Cicadae Periostracum",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u5e38\u5c71",
        "herb_pinyin": "Changshan",
        "herb_en_name": "Dichroae Radix",
        "child_cn_name": "\u6d8c\u5410\u836f",
        "child_en_name": "Emetic Medicinal"
    }, {
        "herb_cn_name": "\u8f66\u524d\u8349",
        "herb_pinyin": "Cheqiancao",
        "herb_en_name": "Plantaginis Herba",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u8f66\u524d\u5b50",
        "herb_pinyin": "Cheqianzi",
        "herb_en_name": "Plantaginis Semen",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u6c89\u9999",
        "herb_pinyin": "Chenxiang",
        "herb_en_name": "Linderae Radix",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u9648\u76ae",
        "herb_pinyin": "Chenpi",
        "herb_en_name": "Citrus Reticulata",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u8d64\u828d",
        "herb_pinyin": "Chishao",
        "herb_en_name": "Radix Paeoniae Rubra",
        "child_cn_name": "\u6e05\u70ed\u51c9\u8840\u836f",
        "child_en_name": "Heat Clearing Blood Cooling Drugs"
    }, {
        "herb_cn_name": "\u8d64\u5c0f\u8c46",
        "herb_pinyin": "Chixiaodou",
        "herb_en_name": "Phaseoli Semen",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u833a\u851a\u5b50",
        "herb_pinyin": "Chongweizi",
        "herb_en_name": "Leonuri Fructus",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u81ed\u68a7\u6850",
        "herb_pinyin": "Chouwutong",
        "herb_en_name": "Clerodendrum Trichotomum Thunb",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6e05\u70ed\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Heatclearing Medicinal"
    }, {
        "herb_cn_name": "\u696e\u5b9e\u5b50",
        "herb_pinyin": "Chushiziu",
        "herb_en_name": "Broussonetiae Fructus",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u5ddd\u8d1d\u6bcd",
        "herb_pinyin": "Chuanbeimu",
        "herb_en_name": "Fritiliariae Irrhosae Bulbus",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u5ddd\u69ff\u76ae",
        "herb_pinyin": "Chuanjinpi",
        "herb_en_name": "Cortex Hibisci",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5ddd\u695d\u5b50",
        "herb_pinyin": "Chuanlianzi",
        "herb_en_name": "Toosendan Fructus",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u5ddd\u6728\u901a",
        "herb_pinyin": "Chuanmutong",
        "herb_en_name": "Clematidis Armandii Caulis",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u5ddd\u725b\u819d",
        "herb_pinyin": "Chuanniuxi",
        "herb_en_name": "Cyathulae Radix",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u5ddd\u5c04\u5e72",
        "herb_pinyin": "Chuanshegan",
        "herb_en_name": "Iridis Tectori Rhizoma",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5ddd\u4e4c",
        "herb_pinyin": "Chuanwu",
        "herb_en_name": "Aconiti Radix",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u5ddd\u828e",
        "herb_pinyin": "Chuanxiong",
        "herb_en_name": "Chuanxiong Rhizoma",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u7a7f\u5c71\u9f99",
        "herb_pinyin": "Chuanshanlong",
        "herb_en_name": "Rhizoma Dioscoreae Nipponicae",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6e05\u70ed\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Heatclearing Medicinal"
    }, {
        "herb_cn_name": "\u7a7f\u5fc3\u83b2",
        "herb_pinyin": "Chuanxinlian",
        "herb_en_name": "Andrographis Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5782\u76c6\u8349",
        "herb_pinyin": "Chuipencao",
        "herb_en_name": "Sedi Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u693f\u76ae",
        "herb_pinyin": "Chunpi",
        "herb_en_name": "Ailanthi Cortex",
        "child_cn_name": "\u6e05\u70ed\u71e5\u6e7f\u836f",
        "child_en_name": "Heat-Clearing And Dampnessdrying Medicinal"
    }, {
        "herb_cn_name": "\u8471\u767d",
        "herb_pinyin": "Congbai",
        "herb_en_name": "Allii Fistulost Bulbus",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u5927\u98ce\u5b50",
        "herb_pinyin": "Dafengzi",
        "herb_en_name": "Hydnocarpi Anthelminticae Semen",
        "child_cn_name": "\u89e3\u6bd2\u6740\u866b\u71e5\u6e7f\u6b62\u75d2\u836f",
        "child_en_name": "Medicinal For Detoxification\u3001Parasiticide\u3001Drying Dampness And Relieving Itching"
    }, {
        "herb_cn_name": "\u5927\u8179\u76ae",
        "herb_pinyin": "Dafupi",
        "herb_en_name": "Areca Catechu L.",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u5927\u9ec4",
        "herb_pinyin": "Dahuang",
        "herb_en_name": "Radix Rhei Et Rhizome",
        "child_cn_name": "\u653b\u4e0b\u836f",
        "child_en_name": "Offensive Purgative Medicinal"
    }, {
        "herb_cn_name": "\u5927\u84df",
        "herb_pinyin": "Daji",
        "herb_en_name": "Radix Cirsii Japonici",
        "child_cn_name": "\u51c9\u8840\u6b62\u8840\u836f",
        "child_en_name": "Blood-Cooling Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u5927\u9752\u53f6",
        "herb_pinyin": "Daqingye",
        "herb_en_name": "Isatidis Folium",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5927\u849c",
        "herb_pinyin": "Dasuan",
        "herb_en_name": "Allii Sativi Bulbus",
        "child_cn_name": "\u89e3\u6bd2\u6740\u866b\u71e5\u6e7f\u6b62\u75d2\u836f",
        "child_en_name": "Medicinal For Detoxification\u3001Parasiticide\u3001Drying Dampness And Relieving Itching"
    }, {
        "herb_cn_name": "\u5927\u8840\u85e4",
        "herb_pinyin": "Daxueteng",
        "herb_en_name": "Sargentodoxae Caulis",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5927\u67a3",
        "herb_pinyin": "Dazao",
        "herb_en_name": "Jujubae Fructus",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u5927\u7682\u835a",
        "herb_pinyin": "Dazaojia",
        "herb_en_name": "Gleditsiae Fructus",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u73b3\u73b3\u82b1",
        "herb_pinyin": "Daidaihua",
        "herb_en_name": "Citrus Aurantium",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u4e39\u53c2",
        "herb_pinyin": "Danshen",
        "herb_en_name": "Radix Salviae",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u6de1\u8c46\u8c49",
        "herb_pinyin": "Dandouchi",
        "herb_en_name": "Sojae Semen Praeparatum",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u5f53\u5f52",
        "herb_pinyin": "Danggui",
        "herb_en_name": "Angelicae Sinensis Radix",
        "child_cn_name": "\u8865\u8840\u836f",
        "child_en_name": "Blood-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u515a\u53c2",
        "herb_pinyin": "Dangshen",
        "herb_en_name": "Codonopsis Radix",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u5200\u8c46",
        "herb_pinyin": "Daodou",
        "herb_en_name": "Canavaliae Semen",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u5012\u6263\u8349",
        "herb_pinyin": "Daokoucao",
        "herb_en_name": "Achyranthis Asperae Herba",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u706f\u5fc3\u8349",
        "herb_pinyin": "Dengxincao",
        "herb_en_name": "Junci Medulla",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u5730\u8033\u8349",
        "herb_pinyin": "Diercao",
        "herb_en_name": "Hyperici Japonici Herber",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u5730\u67ab\u76ae",
        "herb_pinyin": "Difengpi",
        "herb_en_name": "Illicium Difengpi K. L. B. Et K. I. M.",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u5730\u80a4\u5b50",
        "herb_pinyin": "Difuzi",
        "herb_en_name": "Kochiae Fructus",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u5730\u9aa8\u76ae",
        "herb_pinyin": "Digupi",
        "herb_en_name": "Lycii Cortex",
        "child_cn_name": "\u6e05\u865a\u70ed\u836f",
        "child_en_name": "Asthenic Heat Dispelling Drugs"
    }, {
        "herb_cn_name": "\u5730\u9526\u8349",
        "herb_pinyin": "Dijincao",
        "herb_en_name": "Euphorbiae Humifusae Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5730\u6986",
        "herb_pinyin": "Diyu",
        "herb_en_name": "Radix Sanguisorbae",
        "child_cn_name": "\u51c9\u8840\u6b62\u8840\u836f",
        "child_en_name": "Blood-Cooling Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u4e01\u516c\u85e4",
        "herb_pinyin": "Dinggongteng",
        "herb_en_name": "Erycibe Obtusifolia Benth",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u4e01\u9999",
        "herb_pinyin": "Dingxiang",
        "herb_en_name": "Caryophylliflos",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u51ac\u866b\u590f\u8349",
        "herb_pinyin": "Dongchongxiacao",
        "herb_en_name": "Corayceps",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u51ac\u74dc\u76ae",
        "herb_pinyin": "Dongguapi",
        "herb_en_name": "Benincasae Exocarpium",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u51ac\u74dc\u5b50",
        "herb_pinyin": "Dongguazi",
        "herb_en_name": "Benincasae Semen",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u51ac\u8475\u679c",
        "herb_pinyin": "Dongkuiguo",
        "herb_en_name": "Malvae Fructus",
        "child_cn_name": "\u62d4\u6bd2\u5316\u8150\u751f\u808c\u836f",
        "child_en_name": "External Medicinal (Draw Out Toxin, Resolve Putridity)"
    }, {
        "herb_cn_name": "\u8c46\u853b",
        "herb_pinyin": "Doukou",
        "herb_en_name": "Alpinia Katsumadai Hayat",
        "child_cn_name": "\u5316\u6e7f\u836f",
        "child_en_name": "Dampness Removing Drugs"
    }, {
        "herb_cn_name": "\u72ec\u6d3b",
        "herb_pinyin": "Duhuo",
        "herb_en_name": "Radix Angelicae Biseratae",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u675c\u4ef2",
        "herb_pinyin": "Duzhong",
        "herb_en_name": "Eucommiae Cortex",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u675c\u4ef2\u53f6",
        "herb_pinyin": "Duzhongye",
        "herb_en_name": "Eucommiae Folium",
        "child_cn_name": "\u62d4\u6bd2\u5316\u8150\u751f\u808c\u836f",
        "child_en_name": "External Medicinal (Draw Out Toxin, Resolve Putridity)"
    }, {
        "herb_cn_name": "\u65ad\u8840\u6d41",
        "herb_pinyin": "Duanxueliu",
        "herb_en_name": "Herba Clinopodii Polycephali.",
        "child_cn_name": "\u51c9\u8840\u6b62\u8840\u836f",
        "child_en_name": "Blood-Cooling Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u83aa\u672f",
        "herb_pinyin": "Ezhu",
        "herb_en_name": "Curcumae Rhizoma",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u9e45\u4e0d\u98df\u8349",
        "herb_pinyin": "Ebushicao",
        "herb_en_name": "Centipedae Herba",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u513f\u8336",
        "herb_pinyin": "Ercha",
        "herb_en_name": "Catechu",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u756a\u6cfb\u53f6",
        "herb_pinyin": "Fanxieye",
        "herb_en_name": "Sennae Folium",
        "child_cn_name": "\u653b\u4e0b\u836f",
        "child_en_name": "Offensive Purgative Medicinal"
    }, {
        "herb_cn_name": "\u7ffb\u767d\u8349",
        "herb_pinyin": "Fanbaicao",
        "herb_en_name": "Potentillae Discoloris Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u9632\u98ce",
        "herb_pinyin": "Fangfeng",
        "herb_en_name": "Saposhnikoviae Radix",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u9632\u5df1",
        "herb_pinyin": "Fangji",
        "herb_en_name": "Stephaniae Tetrandrae Radix",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6e05\u70ed\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Heatclearing Medicinal"
    }, {
        "herb_cn_name": "\u7c89\u8406\u85a2",
        "herb_pinyin": "Fenbixie",
        "herb_en_name": "Dioscoreae Hypoglaucae Rhizoma",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u51e4\u5c3e\u8349",
        "herb_pinyin": "Fengweicao",
        "herb_en_name": "Pteridis Multifidae Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u51e4\u4ed9\u900f\u9aa8\u8349",
        "herb_pinyin": "Fengxiantougucao",
        "herb_en_name": "Impatiens Balsamina",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u51e4\u773c\u8349",
        "herb_pinyin": "Fengyancao",
        "herb_en_name": "Ailanthi Altissimae Fructus",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u4f5b\u624b",
        "herb_pinyin": "Foshou",
        "herb_en_name": "Citri Sarcodactylis Fructus",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u832f\u82d3",
        "herb_pinyin": "Fuling",
        "herb_en_name": "Poria Cocos(Schw.) Wolf.",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u6d6e\u840d",
        "herb_pinyin": "Fuping",
        "herb_en_name": "Spirodelae Herba",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u9644\u5b50",
        "herb_pinyin": "Fuzi",
        "herb_en_name": "Aconiti Lateralis Radix Praeparata",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u8986\u76c6\u5b50",
        "herb_pinyin": "Fupenzi",
        "herb_en_name": "Rubi Fructus",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u7518\u8349",
        "herb_pinyin": "Gancao",
        "herb_en_name": "licorice",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u7518\u677e",
        "herb_pinyin": "Gansong",
        "herb_en_name": "Nardostachyos Radix Et Rhizoma",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u7518\u9042",
        "herb_pinyin": "Gansui",
        "herb_en_name": "Kansui Radix",
        "child_cn_name": "\u901a\u6c34\u836f",
        "child_en_name": "Drastic Purgatives"
    }, {
        "herb_cn_name": "\u5e72\u59dc",
        "herb_pinyin": "Ganjiang",
        "herb_en_name": "Zingiberis Rhizoma",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u9ad8\u826f\u59dc",
        "herb_pinyin": "Gaoliangjiang",
        "herb_en_name": "Alpiniae Officinarum Rhizome",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u85c1\u672c",
        "herb_pinyin": "Gaoben",
        "herb_en_name": "Ligustici Rhizoma Et Radix",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u845b\u82b1",
        "herb_pinyin": "Gehua",
        "herb_en_name": "Puerariae Flos",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u529f\u52b3\u6728",
        "herb_pinyin": "Gonglaomu",
        "herb_en_name": "Mahoniae Caulis",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u94a9\u85e4",
        "herb_pinyin": "Gouteng",
        "herb_en_name": "Uncariae Ramulus Cumuncis",
        "child_cn_name": "\u5e73\u809d\u7184\u98ce\u836f",
        "child_en_name": "Liver-Pacifying Wind-Extinguishing Medicinal"
    }, {
        "herb_cn_name": "\u67b8\u9aa8\u53f6",
        "herb_pinyin": "Gouguye",
        "herb_en_name": "Folium Ilicis Cornutae",
        "child_cn_name": "\u6e05\u865a\u70ed\u836f",
        "child_en_name": "Asthenic Heat Dispelling Drugs"
    }, {
        "herb_cn_name": "\u67b8\u675e\u5b50",
        "herb_pinyin": "Gouqizi",
        "herb_en_name": "Lycii Fructus",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u8c37\u7cbe\u8349",
        "herb_pinyin": "Gujingcao",
        "herb_en_name": "Eriocauli Flos",
        "child_cn_name": "\u6e05\u70ed\u6cfb\u706b\u836f",
        "child_en_name": "Fire Purging Drugs"
    }, {
        "herb_cn_name": "\u9aa8\u788e\u8865",
        "herb_pinyin": "Gusuibu",
        "herb_en_name": "Drynariae Rhizoma",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u74dc\u8482",
        "herb_pinyin": "Guadi",
        "herb_en_name": "Calyx Cucumis",
        "child_cn_name": "\u6d8c\u5410\u836f",
        "child_en_name": "Emetic Medicinal"
    }, {
        "herb_cn_name": "\u74dc\u848c",
        "herb_pinyin": "Gualou",
        "herb_en_name": "Trichosanthes Kirilowii Maxim",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u5173\u9ec4\u67cf",
        "herb_pinyin": "Guanhuangbo",
        "herb_en_name": "Phellodendri Amurensis Cortex",
        "child_cn_name": "\u6e05\u70ed\u71e5\u6e7f\u836f",
        "child_en_name": "Heat-Clearing And Dampnessdrying Medicinal"
    }, {
        "herb_cn_name": "\u8d2f\u53f6\u91d1\u4e1d\u6843",
        "herb_pinyin": "Guanyejinsitao",
        "herb_en_name": "Herbahypericiperforati",
        "child_cn_name": "\u6536\u655b\u6b62\u8840\u836f",
        "child_en_name": "Astringent Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u8d2f\u4f17",
        "herb_pinyin": "Guanzhong",
        "herb_en_name": "Fortunes Bossfern Rhizome",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5e7f\u85ff\u9999",
        "herb_pinyin": "Guanghuoxiang",
        "herb_en_name": "Pogostemon Cablin (Blanco) Benth.",
        "child_cn_name": "\u5316\u6e7f\u836f",
        "child_en_name": "Dampness Removing Drugs"
    }, {
        "herb_cn_name": "\u5e7f\u67a3",
        "herb_pinyin": "Guangzao",
        "herb_en_name": "Choerospondiatis Fructus",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u9b3c\u7bad\u7fbd",
        "herb_pinyin": "Guijianyu",
        "herb_en_name": "Euonymi Alati Ramulus",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u9b3c\u9488\u8349",
        "herb_pinyin": "Guizhencao",
        "herb_en_name": "Bidentis Bipinnatae Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u6842\u679d",
        "herb_pinyin": "Guizhi",
        "herb_en_name": "Cinnamomi Ramulus",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u6d77\u98ce\u85e4",
        "herb_pinyin": "Haifengteng",
        "herb_en_name": "Caulis Piperis Kadsurae",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u6d77\u91d1\u6c99",
        "herb_pinyin": "Haijinsha",
        "herb_en_name": "Lygodii Spora",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u6d77\u6850\u76ae",
        "herb_pinyin": "Haitongpi",
        "herb_en_name": "Cortex Erythrinae",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6e05\u70ed\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Heatclearing Medicinal"
    }, {
        "herb_cn_name": "\u6d77\u85fb",
        "herb_pinyin": "Haizao",
        "herb_en_name": "Sargassum",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u8bc3\u5b50",
        "herb_pinyin": "Hezi",
        "herb_en_name": "Chebulae Fructus",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u8377\u53f6",
        "herb_pinyin": "Heye",
        "herb_en_name": "Folium Nelumbinis",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u6838\u6843\u4ec1",
        "herb_pinyin": "Hetaoren",
        "herb_en_name": "Juglandis Semen",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u9e64\u8671",
        "herb_pinyin": "Heshi",
        "herb_en_name": "Carpesiumabrotanoidesl.",
        "child_cn_name": "\u9a71\u866b\u836f",
        "child_en_name": "Antiparasitic Drugs"
    }, {
        "herb_cn_name": "\u9ed1\u8c46",
        "herb_pinyin": "Heidou",
        "herb_en_name": "Sojae Semen Nigrum",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u9ed1\u8001\u864e",
        "herb_pinyin": "Heilaohu",
        "herb_en_name": "Kadsurae Coccineae Radix Et Caulis",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u9ed1\u829d\u9ebb",
        "herb_pinyin": "Heizhima",
        "herb_en_name": "Sesami Nigrum Semen",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u7ea2\u53c2",
        "herb_pinyin": "Hongshen",
        "herb_en_name": "Ginsen Radix Et Rhizoma Rubra",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u7ea2\u82b1",
        "herb_pinyin": "Honghua",
        "herb_en_name": "Carthami Flos",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u7ea2\u82aa",
        "herb_pinyin": "Hongqi",
        "herb_en_name": "Hedysari Radix",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u7334\u67a3",
        "herb_pinyin": "Houzao",
        "herb_en_name": "Macacae Calcalus Gasteris",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u539a\u6734",
        "herb_pinyin": "Houpu",
        "herb_en_name": "Magnolia Officinalis Rehd Et Wils\uff0e",
        "child_cn_name": "\u5316\u6e7f\u836f",
        "child_en_name": "Dampness Removing Drugs"
    }, {
        "herb_cn_name": "\u80e1\u9ec4\u8fde",
        "herb_pinyin": "Huhuanglian",
        "herb_en_name": "Picrorhizae Rhizoma",
        "child_cn_name": "\u6e05\u865a\u70ed\u836f",
        "child_en_name": "Asthenic Heat Dispelling Drugs"
    }, {
        "herb_cn_name": "\u80e1\u6912",
        "herb_pinyin": "Hujiao",
        "herb_en_name": "Piperis Fructus",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u80e1\u82a6\u5df4",
        "herb_pinyin": "Huluba",
        "herb_en_name": "Trigonellae Semen",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u69f2\u5bc4\u751f",
        "herb_pinyin": "Hujisheng",
        "herb_en_name": "Viscum Angulatum Heyne",
        "child_cn_name": "\u795b\u98ce\u6e7f\u7b4b\u9aa8\u836f",
        "child_en_name": "Wind-Damp-Dispelling And Sinew-Bone-Strengthening Medicinal"
    }, {
        "herb_cn_name": "\u864e\u8033\u8349",
        "herb_pinyin": "Huercao",
        "herb_en_name": "Saxifraga Stolonifera",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u864e\u6756",
        "herb_pinyin": "Huzhang",
        "herb_en_name": "Polygoni Cuspidati Rhizoma Et Radix",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u82b1\u6912",
        "herb_pinyin": "Huajiao",
        "herb_en_name": "Zanthoxyli Pericarpium",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u82b1\u751f\u8863",
        "herb_pinyin": "Huashengyi",
        "herb_en_name": "Peanut Skin",
        "child_cn_name": "\u6536\u655b\u6b62\u8840\u836f",
        "child_en_name": "Astringent Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u534e\u5c71\u53c2",
        "herb_pinyin": "Huashanshen",
        "herb_en_name": "Physochlainae Radix",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u5316\u6a58\u7ea2",
        "herb_pinyin": "Huajuhong",
        "herb_en_name": "Citri Grandis Exocarpium",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u69d0\u82b1",
        "herb_pinyin": "Huaihua",
        "herb_en_name": "Sophora Japonica L.",
        "child_cn_name": "\u51c9\u8840\u6b62\u8840\u836f",
        "child_en_name": "Blood-Cooling Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u69d0\u89d2",
        "herb_pinyin": "Huaijiao",
        "herb_en_name": "Fructussophorae",
        "child_cn_name": "\u51c9\u8840\u6b62\u8840\u836f",
        "child_en_name": "Blood-Cooling Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u9ec4\u67cf",
        "herb_pinyin": "Huangbo",
        "herb_en_name": "Phellodendri Chinrnsis Cortex",
        "child_cn_name": "\u6e05\u70ed\u71e5\u6e7f\u836f",
        "child_en_name": "Heat-Clearing And Dampnessdrying Medicinal"
    }, {
        "herb_cn_name": "\u9ec4\u7cbe",
        "herb_pinyin": "Huangjing",
        "herb_en_name": "Polygonati Rhizoma",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u9ec4\u8fde",
        "herb_pinyin": "Huanglian",
        "herb_en_name": "Coptidis Rhizoma",
        "child_cn_name": "\u6e05\u70ed\u71e5\u6e7f\u836f",
        "child_en_name": "Heat-Clearing And Dampnessdrying Medicinal"
    }, {
        "herb_cn_name": "\u9ec4\u82aa",
        "herb_pinyin": "Huangqi",
        "herb_en_name": "Hedysarum Multijugum Maxim.",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u9ec4\u82a9",
        "herb_pinyin": "Huangqin",
        "herb_en_name": "Scutellariae Radix",
        "child_cn_name": "\u6e05\u70ed\u71e5\u6e7f\u836f",
        "child_en_name": "Heat-Clearing And Dampnessdrying Medicinal"
    }, {
        "herb_cn_name": "\u9ec4\u836f\u5b50",
        "herb_pinyin": "Huangyaozi",
        "herb_en_name": "Dioscoreaebulbiferae",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u706b\u9ebb\u4ec1",
        "herb_pinyin": "Huomaren",
        "herb_en_name": "Cannabis Sativa L.",
        "child_cn_name": "\u6da6\u4e0b\u836f",
        "child_en_name": "Laxatives"
    }, {
        "herb_cn_name": "\u9e21\u9aa8\u8349",
        "herb_pinyin": "Jigucao",
        "herb_en_name": "Abri Herba",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u9e21\u51a0\u82b1",
        "herb_pinyin": "Jiguanhua",
        "herb_en_name": "Celosia Cristata L.",
        "child_cn_name": "\u6536\u655b\u6b62\u8840\u836f",
        "child_en_name": "Astringent Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u9e21\u5c4e\u85e4",
        "herb_pinyin": "Jishiteng",
        "herb_en_name": "Paederiae Scandentis Herba",
        "child_cn_name": "\u6d88\u98df\u836f",
        "child_en_name": "Digestants"
    }, {
        "herb_cn_name": "\u9e21\u8840\u85e4",
        "herb_pinyin": "Jixueteng",
        "herb_en_name": "Spatholobus Suberectus Dunn",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u79ef\u96ea\u8349",
        "herb_pinyin": "Jixuecao",
        "herb_en_name": "Centella Asiatica (L.) Urban[Hydro-Cotyle Asiatica L.]",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u6025\u6027\u5b50",
        "herb_pinyin": "Jixingzi",
        "herb_en_name": "Impatientis Semen",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u84ba\u85dc",
        "herb_pinyin": "Jili",
        "herb_en_name": "Tribulifructus",
        "child_cn_name": "\u5e73\u809d\u7184\u98ce\u836f",
        "child_en_name": "Liver-Pacifying Wind-Extinguishing Medicinal"
    }, {
        "herb_cn_name": "\u59dc\u9ec4",
        "herb_pinyin": "Jianghuang",
        "herb_en_name": "Curcumaelongae Rhizoma",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u964d\u9999",
        "herb_pinyin": "Jiangxiang",
        "herb_en_name": "Dalbergiae Odoriferae Lignum",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u7ede\u80a1\u84dd",
        "herb_pinyin": "Jiaoguolan",
        "herb_en_name": "Gynostemmae Pentaphylli Herba",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u82a5\u5b50",
        "herb_pinyin": "Jiezi",
        "herb_en_name": "Sinapis Semen",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u91d1\u6cb8\u8349",
        "herb_pinyin": "Jinfeicao",
        "herb_en_name": "Inulae Herba",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u91d1\u679c\u63fd",
        "herb_pinyin": "Jinguolan",
        "herb_en_name": "Tinosporae Radix",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u91d1\u83b2\u82b1",
        "herb_pinyin": "Jinlianhua",
        "herb_en_name": "Trollius Chinensis",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u91d1\u94b1\u8349",
        "herb_pinyin": "Jinqiancao",
        "herb_en_name": "Lysimachiae Herba",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u91d1\u835e\u9ea6",
        "herb_pinyin": "Jinqiaomai",
        "herb_en_name": "Rhizoma Fagopyri Cymosi",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u91d1\u94f6\u82b1",
        "herb_pinyin": "Jinyinhua",
        "herb_en_name": "Lonicerae Japonicae Flos",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u91d1\u6a31\u5b50",
        "herb_pinyin": "Jinyingzi",
        "herb_en_name": "Rosae Laevigatae Fructus",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u91d1\u76cf\u83ca\u82b1",
        "herb_pinyin": "Jinzhanjuhua",
        "herb_en_name": "Calendula Officinalis",
        "child_cn_name": "\u51c9\u8840\u6b62\u8840\u836f",
        "child_en_name": "Blood-Cooling Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u9526\u706f\u7b3c",
        "herb_pinyin": "Jindenglong",
        "herb_en_name": "Calyx Seu Fructus Physalis",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u4eac\u5927\u621f",
        "herb_pinyin": "Jingdaji",
        "herb_en_name": "Radix Euphorbiae Pekinensis",
        "child_cn_name": "\u901a\u6c34\u836f",
        "child_en_name": "Drastic Purgatives"
    }, {
        "herb_cn_name": "\u8346\u82a5",
        "herb_pinyin": "Jingjie",
        "herb_en_name": "Schizonepetae Herba",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u8346\u82a5\u7a57",
        "herb_pinyin": "Jingjiesui",
        "herb_en_name": "Schizonepetae Spica",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u666f\u5929\u4e09\u4e03",
        "herb_pinyin": "Jintiansanqi",
        "herb_en_name": "Sedum Aizoon L.",
        "child_cn_name": "\u5316\u7600\u6b62\u8840\u836f",
        "child_en_name": "Stasis-Resolving Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u97ed\u83dc\u5b50",
        "herb_pinyin": "Jiucaizi",
        "herb_en_name": "Allii Tuberosi Semen",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u6854\u6897",
        "herb_pinyin": "Jiegeng",
        "herb_en_name": "Platycodon Grandiforus",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u83ca\u82b1",
        "herb_pinyin": "Juhua",
        "herb_en_name": "Chrysanthemi Flos",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u83ca\u82e3",
        "herb_pinyin": "Juju",
        "herb_en_name": "Cichorii Radix",
        "child_cn_name": "\u62d4\u6bd2\u5316\u8150\u751f\u808c\u836f",
        "child_en_name": "External Medicinal (Draw Out Toxin, Resolve Putridity)"
    }, {
        "herb_cn_name": "\u6a58\u6838",
        "herb_pinyin": "Juhe",
        "herb_en_name": "Citri Reticulatae Semen",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u6a58\u7ea2",
        "herb_pinyin": "Juhong",
        "herb_en_name": "Citri Exocarpium Rubrum",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u6a58\u7edc",
        "herb_pinyin": "Juluo",
        "herb_en_name": "Citri Fructus Retinervus",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u6a58\u53f6",
        "herb_pinyin": "Juye",
        "herb_en_name": "Citri Reticulatae Folium",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u5377\u67cf",
        "herb_pinyin": "Juanbai",
        "herb_en_name": "Herba Selaginellae Moellendorfii",
        "child_cn_name": "\u5316\u7600\u6b62\u8840\u836f",
        "child_en_name": "Stasis-Resolving Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u51b3\u660e\u5b50",
        "herb_pinyin": "Juemingzi",
        "herb_en_name": "Cassiae Semen",
        "child_cn_name": "\u6e05\u70ed\u6cfb\u706b\u836f",
        "child_en_name": "Fire Purging Drugs"
    }, {
        "herb_cn_name": "\u82e6\u53c2",
        "herb_pinyin": "Kushen",
        "herb_en_name": "Sophorae Flavescentis Radix",
        "child_cn_name": "\u6e05\u70ed\u71e5\u6e7f\u836f",
        "child_en_name": "Heat-Clearing And Dampnessdrying Medicinal"
    }, {
        "herb_cn_name": "\u82e6\u5730\u4e01",
        "herb_pinyin": "Kudiding",
        "herb_en_name": "Corydalis Bungeanae Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u82e6\u4e01\u8336",
        "herb_pinyin": "Kudingcha",
        "herb_en_name": "Ilicis Cornutae Folium Immayuri",
        "child_cn_name": "\u6e05\u70ed\u6cfb\u706b\u836f",
        "child_en_name": "Fire Purging Drugs"
    }, {
        "herb_cn_name": "\u82e6\u695d\u76ae",
        "herb_pinyin": "Kulianpi",
        "herb_en_name": "Meliae Cortex",
        "child_cn_name": "\u9a71\u866b\u836f",
        "child_en_name": "Antiparasitic Drugs"
    }, {
        "herb_cn_name": "\u82e6\u695d\u5b50",
        "herb_pinyin": "Kulianzi",
        "herb_en_name": "Meliae Azedarach Fructus",
        "child_cn_name": "\u9a71\u866b\u836f",
        "child_en_name": "Antiparasitic Drugs"
    }, {
        "herb_cn_name": "\u82e6\u674f\u4ec1",
        "herb_pinyin": "Kuxingren",
        "herb_en_name": "Amygdalus Communis Vas",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u6b3e\u51ac\u82b1",
        "herb_pinyin": "Kuandonghua",
        "herb_en_name": "Farfarae Flos",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u6606\u5e03",
        "herb_pinyin": "Kunbu",
        "herb_en_name": "Thalluslaminariae",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u8fa3\u6912",
        "herb_pinyin": "Lajiao",
        "herb_en_name": "Capsici Fructus",
        "child_cn_name": "\u62d4\u6bd2\u5316\u8150\u751f\u808c\u836f",
        "child_en_name": "External Medicinal (Draw Out Toxin, Resolve Putridity)"
    }, {
        "herb_cn_name": "\u83b1\u83d4\u5b50",
        "herb_pinyin": "Laifuzi",
        "herb_en_name": "Raphani Semen",
        "child_cn_name": "\u6d88\u98df\u836f",
        "child_en_name": "Digestants"
    }, {
        "herb_cn_name": "\u8001\u9e73\u8349",
        "herb_pinyin": "Laoguancao",
        "herb_en_name": "Geranium Wilfordii Maxim.",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u4e86\u54e5\u738b\u6839",
        "herb_pinyin": "Liaogewanggen",
        "herb_en_name": "Wikstroemiae Indicae Rasix",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u96f7\u516c\u85e4",
        "herb_pinyin": "Leigongteng",
        "herb_en_name": "Tripterygii Radix",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u96f7\u4e38",
        "herb_pinyin": "Leiwan",
        "herb_en_name": "Omphalia",
        "child_cn_name": "\u9a71\u866b\u836f",
        "child_en_name": "Antiparasitic Drugs"
    }, {
        "herb_cn_name": "\u8354\u679d\u6838",
        "herb_pinyin": "Lizhihe",
        "herb_en_name": "Litchi Semen",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u8fde\u94b1\u8349",
        "herb_pinyin": "Lianqiancao",
        "herb_en_name": "Glechomae Herba",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u8fde\u7fd8",
        "herb_pinyin": "Lianqiao",
        "herb_en_name": "Forsythiae Fructus",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u83b2\u623f",
        "herb_pinyin": "Lianfang",
        "herb_en_name": "Receptaculum Nelumbinis",
        "child_cn_name": "\u6536\u655b\u6b62\u8840\u836f",
        "child_en_name": "Astringent Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u83b2\u987b",
        "herb_pinyin": "Lianxu",
        "herb_en_name": "Nelumbinis Stamen",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u83b2\u5b50\u5fc3",
        "herb_pinyin": "Lianzixin",
        "herb_en_name": "Nelumbinis Plumula",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u4e24\u9762\u9488",
        "herb_pinyin": "Liangmianzhen",
        "herb_en_name": "Zanthoxylum Nitidum",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u4e24\u5934\u5c16",
        "herb_pinyin": "Liangtoujian",
        "herb_en_name": "Rhizoma Anemones Raddeanae",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u84fc\u5927\u9752\u53f6",
        "herb_pinyin": "Liaodaqingye",
        "herb_en_name": "Polygoni Tinctorii Foliu",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u7075\u829d",
        "herb_pinyin": "Lingzhi",
        "herb_en_name": "Ganoderma",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u51cc\u9704\u82b1",
        "herb_pinyin": "Lingxiaohua",
        "herb_en_name": "Campsis Flos",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u96f6\u9675\u9999",
        "herb_pinyin": "Linglingxiang",
        "herb_en_name": "Lysimachiae Foenigraeci Herba",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u9f99\u80c6",
        "herb_pinyin": "Longdan",
        "herb_en_name": "Gentianae Radix Et Rhozima",
        "child_cn_name": "\u6e05\u70ed\u71e5\u6e7f\u836f",
        "child_en_name": "Heat-Clearing And Dampnessdrying Medicinal"
    }, {
        "herb_cn_name": "\u9f99\u8475",
        "herb_pinyin": "Longkui",
        "herb_en_name": "Solanum Nigrum Linn.",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u9f99\u8137\u53f6",
        "herb_pinyin": "Longliye",
        "herb_en_name": "Aauropi Folium",
        "child_cn_name": "\u62d4\u6bd2\u5316\u8150\u751f\u808c\u836f",
        "child_en_name": "External Medicinal (Draw Out Toxin, Resolve Putridity)"
    }, {
        "herb_cn_name": "\u6f0f\u82a6",
        "herb_pinyin": "Loulu",
        "herb_en_name": "Rhapontici Radix",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u82a6\u6839",
        "herb_pinyin": "Lugen",
        "herb_en_name": "Phragmitis Rhizoma",
        "child_cn_name": "\u6e05\u70ed\u6cfb\u706b\u836f",
        "child_en_name": "Fire Purging Drugs"
    }, {
        "herb_cn_name": "\u82a6\u835f",
        "herb_pinyin": "Luhui",
        "herb_en_name": "Aloe",
        "child_cn_name": "\u653b\u4e0b\u836f",
        "child_en_name": "Offensive Purgative Medicinal"
    }, {
        "herb_cn_name": "\u9e7f\u8854\u8349",
        "herb_pinyin": "Luxiancao",
        "herb_en_name": "Herba Pyrolae",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u8def\u8def\u901a",
        "herb_pinyin": "Lulutong",
        "herb_en_name": "Fructuslipuidambaris",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u7f57\u5e03\u9ebb\u53f6",
        "herb_pinyin": "Luobumaye",
        "herb_en_name": "Apocyniveneti Folium",
        "child_cn_name": "\u5e73\u809d\u7184\u98ce\u836f",
        "child_en_name": "Liver-Pacifying Wind-Extinguishing Medicinal"
    }, {
        "herb_cn_name": "\u7f57\u6c49\u679c",
        "herb_pinyin": "Luohanguo",
        "herb_en_name": "Momordicae Fructus",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u7edc\u77f3\u85e4",
        "herb_pinyin": "Luoshiteng",
        "herb_en_name": "Trachelospermumjasminoides",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6e05\u70ed\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Heatclearing Medicinal"
    }, {
        "herb_cn_name": "\u7eff\u8c46",
        "herb_pinyin": "Lvdou",
        "herb_en_name": "Vigna Radiata",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u844e\u8349",
        "herb_pinyin": "Lvcao",
        "herb_en_name": "Humulus Scandens (Lour.) Merr.",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u9ebb\u9ec4",
        "herb_pinyin": "Mahuang",
        "herb_en_name": "Ephedra Herba",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u9ebb\u9ec4\u6839",
        "herb_pinyin": "Mahuanggen",
        "herb_en_name": "Ephedrae Radix Et Rhizoma",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u9a6c\u97ad\u8349",
        "herb_pinyin": "Mabiancao",
        "herb_en_name": "Verbenae Herb",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u9a6c\u52c3",
        "herb_pinyin": "Mabo",
        "herb_en_name": "Lasiosphaera Seu Calvatia",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u9a6c\u9f7f\u82cb",
        "herb_pinyin": "Machixian",
        "herb_en_name": "Portulacae Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u9a6c\u515c\u94c3",
        "herb_pinyin": "Madouling",
        "herb_en_name": "Aristolochiae Fructus",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u9a6c\u94b1\u5b50",
        "herb_pinyin": "Maqianzi",
        "herb_en_name": "Strychni Semen",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u9a6c\u5c3e\u83b2",
        "herb_pinyin": "Maweilian",
        "herb_en_name": "Thalictri Glandulosissimi Et",
        "child_cn_name": "\u6e05\u70ed\u71e5\u6e7f\u836f",
        "child_en_name": "Heat-Clearing And Dampnessdrying Medicinal"
    }, {
        "herb_cn_name": "\u9ea6\u82bd",
        "herb_pinyin": "Maiya",
        "herb_en_name": "Hordei Fructus Germinatus",
        "child_cn_name": "\u6d88\u98df\u836f",
        "child_en_name": "Digestants"
    }, {
        "herb_cn_name": "\u6ee1\u5c71\u7ea2",
        "herb_pinyin": "Manshanhong",
        "herb_en_name": "Rhododendri Daurici Folium",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u8513\u8346\u5b50",
        "herb_pinyin": "Manjingzi",
        "herb_en_name": "Viticis Fructus",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u732b\u773c\u8349",
        "herb_pinyin": "Maoyancao",
        "herb_en_name": "Lunulatae Herba",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u732b\u722a\u8349",
        "herb_pinyin": "Maozhaocao",
        "herb_en_name": "Ranunculi Ternati Radix",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u6ca1\u836f",
        "herb_pinyin": "Moyao",
        "herb_en_name": "Myrrha",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u73ab\u7470\u82b1",
        "herb_pinyin": "Meiguihua",
        "herb_en_name": "Rose Rugosae Flos",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u6885\u82b1",
        "herb_pinyin": "Meihua",
        "herb_en_name": "Mume Flos",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u7315\u7334\u6843\u6839",
        "herb_pinyin": "Mihoutaogen",
        "herb_en_name": "Actinidia Chinensis Planch",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5bc6\u8499\u82b1",
        "herb_pinyin": "Mimenghua",
        "herb_en_name": "Buddlejae Flos",
        "child_cn_name": "\u6e05\u70ed\u6cfb\u706b\u836f",
        "child_en_name": "Fire Purging Drugs"
    }, {
        "herb_cn_name": "\u7ef5\u8406\u85a2",
        "herb_pinyin": "Mianbixie",
        "herb_en_name": "Dioscoreae Septemlo Bae Rhizoma",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u58a8\u65f1\u83b2",
        "herb_pinyin": "Mohanlian",
        "herb_en_name": "Ecliptae Herba",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u7261\u4e39\u76ae",
        "herb_pinyin": "Mudanpi",
        "herb_en_name": "Cortex Moutan",
        "child_cn_name": "\u6e05\u70ed\u51c9\u8840\u836f",
        "child_en_name": "Heat Clearing Blood Cooling Drugs"
    }, {
        "herb_cn_name": "\u7261\u8346\u53f6",
        "herb_pinyin": "Mujingye",
        "herb_en_name": "Viticis Negundo Folium",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u7261\u8346\u5b50",
        "herb_pinyin": "Mujingzi",
        "herb_en_name": "Viticis Cannabifoliae Fructus",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u6728\u9cd6\u5b50",
        "herb_pinyin": "Mubiezi",
        "herb_en_name": "Momordicae Semen",
        "child_cn_name": "\u62d4\u6bd2\u5316\u8150\u751f\u808c\u836f",
        "child_en_name": "External Medicinal (Draw Out Toxin, Resolve Putridity)"
    }, {
        "herb_cn_name": "\u6728\u74dc",
        "herb_pinyin": "Mugau",
        "herb_en_name": "Chaenomeles Sinensis (Thouin) Koehne",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u6728\u8774\u8776",
        "herb_pinyin": "Muhudie",
        "herb_en_name": "Oroxyli Semen",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u6728\u68c9\u82b1",
        "herb_pinyin": "Mumianhua",
        "herb_en_name": "Gossampiniflos",
        "child_cn_name": "\u62d4\u6bd2\u5316\u8150\u751f\u808c\u836f",
        "child_en_name": "External Medicinal (Draw Out Toxin, Resolve Putridity)"
    }, {
        "herb_cn_name": "\u6728\u901a",
        "herb_pinyin": "Mutong",
        "herb_en_name": "Caulis Akebiae",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u6728\u9999",
        "herb_pinyin": "Muxiang",
        "herb_en_name": "Aucklandiae Radix",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u6728\u8d3c",
        "herb_pinyin": "Muzei",
        "herb_en_name": "Equiseti Hiemalis Herba",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u5893\u5934\u56de",
        "herb_pinyin": "Mutouhui",
        "herb_en_name": "Et Radix Patriniae Rhizoma",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5357\u74dc\u5b50",
        "herb_pinyin": "Nanguazi",
        "herb_en_name": "Cucurbitae Moschatae Semen",
        "child_cn_name": "\u9a71\u866b\u836f",
        "child_en_name": "Antiparasitic Drugs"
    }, {
        "herb_cn_name": "\u5357\u9e64\u8671",
        "herb_pinyin": "Nanheshi",
        "herb_en_name": "Fructus Carotae",
        "child_cn_name": "\u9a71\u866b\u836f",
        "child_en_name": "Antiparasitic Drugs"
    }, {
        "herb_cn_name": "\u5357\u6c99\u53c2",
        "herb_pinyin": "Nanshashen",
        "herb_en_name": "Adenophprae Ae Radix",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u5357\u86c7\u85e4\u679c",
        "herb_pinyin": "Nanshetengguo",
        "herb_en_name": "Celastri Orbiculati Fructus",
        "child_cn_name": "\u5b89\u795e\u836f",
        "child_en_name": "Tranguilizing Medicinal"
    }, {
        "herb_cn_name": "\u5357\u4e94\u5473\u5b50",
        "herb_pinyin": "Nawuweizi",
        "herb_en_name": "Schisandrae Sphenantherae Fructus",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u95f9\u7f8a\u82b1",
        "herb_pinyin": "Naoyanghua",
        "herb_en_name": "Rhododendronmolle",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u725b\u84a1\u5b50",
        "herb_pinyin": "Niubangzi",
        "herb_en_name": "Fructus Arctii",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u725b\u5927\u529b",
        "herb_pinyin": "Niudali",
        "herb_en_name": "Millettiae Speciosae Radix",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u725b\u9ec4",
        "herb_pinyin": "Niuhuang",
        "herb_en_name": "Bovis Calculus",
        "child_cn_name": "\u5f00\u7a8d\u836f",
        "child_en_name": "Resuscitative Stimulant; Resuscitative Medicinal"
    }, {
        "herb_cn_name": "\u725b\u819d",
        "herb_pinyin": "Niuxi",
        "herb_en_name": "Achyranthis Bidentatae Radix",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u7cef\u7a3b\u6839",
        "herb_pinyin": "Nuodaogen",
        "herb_en_name": "Oryzae Glutinosae Radix",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u5973\u8d1e\u5b50",
        "herb_pinyin": "Nvzhenzi",
        "herb_en_name": "Fructus Ligustri Lucidi",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u85d5\u8282",
        "herb_pinyin": "Oujie",
        "herb_en_name": "Nodus Nelumbinis Rhizomatis",
        "child_cn_name": "\u6536\u655b\u6b62\u8840\u836f",
        "child_en_name": "Astringent Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u80d6\u5927\u6d77",
        "herb_pinyin": "Pangdahai",
        "herb_en_name": "Sterculiae Lychnophorae Semen",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u4f69\u5170",
        "herb_pinyin": "Peilan",
        "herb_en_name": "Eupatorium Fortunei Turcz",
        "child_cn_name": "\u5316\u6e7f\u836f",
        "child_en_name": "Dampness Removing Drugs"
    }, {
        "herb_cn_name": "\u6787\u6777\u53f6",
        "herb_pinyin": "Pipaye",
        "herb_en_name": "Eriobotryae Folium",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u5e73\u8d1d\u6bcd",
        "herb_pinyin": "Pingbeimu",
        "herb_en_name": "Fritillariaeussuriensis Bulbus",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u84b2\u9ec4",
        "herb_pinyin": "Puhuang",
        "herb_en_name": "Pollen Typhae",
        "child_cn_name": "\u5316\u7600\u6b62\u8840\u836f",
        "child_en_name": "Stasis-Resolving Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u8360\u83dc",
        "herb_pinyin": "Jicai",
        "herb_en_name": "Capsellae Herba",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u5343\u65a4\u62d4",
        "herb_pinyin": "Qianjinba",
        "herb_en_name": "Flemingia Prostrata Roxb",
        "child_cn_name": "\u795b\u98ce\u6e7f\u7b4b\u9aa8\u836f",
        "child_en_name": "Wind-Damp-Dispelling And Sinew-Bone-Strengthening Medicinal"
    }, {
        "herb_cn_name": "\u5343\u91d1\u5b50",
        "herb_pinyin": "Qianjinzi",
        "herb_en_name": "Semen Euphorbiae",
        "child_cn_name": "\u901a\u6c34\u836f",
        "child_en_name": "Drastic Purgatives"
    }, {
        "herb_cn_name": "\u5343\u5e74\u5065",
        "herb_pinyin": "Qiannianjian",
        "herb_en_name": "Homalomena Occulta (Lour.) Schott",
        "child_cn_name": "\u795b\u98ce\u6e7f\u7b4b\u9aa8\u836f",
        "child_en_name": "Wind-Damp-Dispelling And Sinew-Bone-Strengthening Medicinal"
    }, {
        "herb_cn_name": "\u5343\u65e5\u7ea2",
        "herb_pinyin": "Qianrihong",
        "herb_en_name": "Gomphrenae Globosae Flos Seu Herba",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u7275\u725b\u5b50",
        "herb_pinyin": "Qianniuzi",
        "herb_en_name": "Semen Pharbitidis",
        "child_cn_name": "\u901a\u6c34\u836f",
        "child_en_name": "Drastic Purgatives"
    }, {
        "herb_cn_name": "\u524d\u80e1",
        "herb_pinyin": "Qianhu",
        "herb_en_name": "Peucedani Radix",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u82a1\u5b9e",
        "herb_pinyin": "Qianshi",
        "herb_en_name": "Euryales Semen",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u831c\u8349",
        "herb_pinyin": "Qiancao",
        "herb_en_name": "Rubia Cordifolia",
        "child_cn_name": "\u5316\u7600\u6b62\u8840\u836f",
        "child_en_name": "Stasis-Resolving Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u7f8c\u6d3b",
        "herb_pinyin": "Qianghuo",
        "herb_en_name": "Notopterygii Rhizoma Et Radix",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u8304\u6839",
        "herb_pinyin": "Qiegeng",
        "herb_en_name": "Solanum Melongena L",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6e05\u70ed\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Heatclearing Medicinal"
    }, {
        "herb_cn_name": "\u79e6\u827d",
        "herb_pinyin": "Qinjia",
        "herb_en_name": "Gentiana Macrophylla Pall",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6e05\u70ed\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Heatclearing Medicinal"
    }, {
        "herb_cn_name": "\u79e6\u76ae",
        "herb_pinyin": "Qinpi",
        "herb_en_name": "Fraxini Cortex",
        "child_cn_name": "\u6e05\u70ed\u71e5\u6e7f\u836f",
        "child_en_name": "Heat-Clearing And Dampnessdrying Medicinal"
    }, {
        "herb_cn_name": "\u9752\u9edb",
        "herb_pinyin": "Qingdai",
        "herb_en_name": "Indigo Naturalis",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u9752\u98ce\u85e4",
        "herb_pinyin": "Qingfengteng",
        "herb_en_name": "Caulis Sinomenii",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u9752\u679c",
        "herb_pinyin": "Qingguo",
        "herb_en_name": "Canarii Fructus",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u9752\u84bf",
        "herb_pinyin": "Qinghao",
        "herb_en_name": "Artemisia Annua L.",
        "child_cn_name": "\u6e05\u865a\u70ed\u836f",
        "child_en_name": "Asthenic Heat Dispelling Drugs"
    }, {
        "herb_cn_name": "\u9752\u76ae",
        "herb_pinyin": "Qingpi",
        "herb_en_name": "Citri Reticulatae Pericarpium Viride",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u9752\u8459\u5b50",
        "herb_pinyin": "Qingxiangzi",
        "herb_en_name": "Celosiae Semen",
        "child_cn_name": "\u6e05\u70ed\u6cfb\u706b\u836f",
        "child_en_name": "Fire Purging Drugs"
    }, {
        "herb_cn_name": "\u9752\u53f6\u80c6",
        "herb_pinyin": "Qingyedan",
        "herb_en_name": "Swertiae Mileensis Herba",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u82d8\u9ebb\u5b50",
        "herb_pinyin": "Qingmazi",
        "herb_en_name": "Abutili Semen",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u77bf\u9ea6",
        "herb_pinyin": "Qumai",
        "herb_en_name": "Dianthi Herba",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u62f3\u53c2",
        "herb_pinyin": "Quanshen",
        "herb_en_name": "Bistortae Rhizoma",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u4eba\u53c2",
        "herb_pinyin": "Renshen",
        "herb_en_name": "Panax Ginseng C. A. Mey.",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u4eba\u53c2\u53f6",
        "herb_pinyin": "Renshenye",
        "herb_en_name": "Ginseng Folium",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u8089\u82c1\u84c9",
        "herb_pinyin": "Roucongrong",
        "herb_en_name": "Cistanches Herba",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u8089\u8c46\u853b",
        "herb_pinyin": "Roudoukou",
        "herb_en_name": "Myristicae Semen",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u8089\u6842",
        "herb_pinyin": "Rougui",
        "herb_en_name": "Cinnanmomi Cortex",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u4e73\u9999",
        "herb_pinyin": "Ruxiang",
        "herb_en_name": "Olibanun",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u8564\u4ec1",
        "herb_pinyin": "Ruiren",
        "herb_en_name": "Prinsepiae Nux",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u4e09\u767d\u8349",
        "herb_pinyin": "Sanbaicao",
        "herb_en_name": "Saururi Herba",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u4e09\u5206\u4e09",
        "herb_pinyin": "Sanfensan",
        "herb_en_name": "Anisodus Acutangulus C. Y. Wu Et C .Chen Ex C. Che",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u4e09\u68f1",
        "herb_pinyin": "Sanleng",
        "herb_en_name": "Sparganii Rhizoma",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u4e09\u4e03",
        "herb_pinyin": "Sanqi",
        "herb_en_name": "Panax Notoginseng (Burk.) F. H. Chen Ex C. Chow",
        "child_cn_name": "\u5316\u7600\u6b62\u8840\u836f",
        "child_en_name": "Stasis-Resolving Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u4e09\u4e03\u82b1",
        "herb_pinyin": "Sanqihua",
        "herb_en_name": "Notoginseng Flos",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u6851\u767d\u76ae",
        "herb_pinyin": "Sangbaipi",
        "herb_en_name": "Mori Cortex",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u6851\u5bc4\u751f",
        "herb_pinyin": "Sangjisheng",
        "herb_en_name": "Herba Taxilli",
        "child_cn_name": "\u795b\u98ce\u6e7f\u7b4b\u9aa8\u836f",
        "child_en_name": "Wind-Damp-Dispelling And Sinew-Bone-Strengthening Medicinal"
    }, {
        "herb_cn_name": "\u6851\u6939",
        "herb_pinyin": "Sangsheng",
        "herb_en_name": "Mori Fructus",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u6851\u53f6",
        "herb_pinyin": "Sangye",
        "herb_en_name": "Mori Follum",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u6851\u679d",
        "herb_pinyin": "Sangzhi",
        "herb_en_name": "Ramulus Mori",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6e05\u70ed\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Heatclearing Medicinal"
    }, {
        "herb_cn_name": "\u6c99\u68d8",
        "herb_pinyin": "Shaji",
        "herb_en_name": "Hippophae Fructus",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u6c99\u82d1\u5b50",
        "herb_pinyin": "Shayuanzi",
        "herb_en_name": "Astragali Cpmplanatisemen",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u7802\u4ec1",
        "herb_pinyin": "Sharen",
        "herb_en_name": "Amomum Aurantiacum H. T. Tsai Et S. W. Zhao",
        "child_cn_name": "\u5316\u6e7f\u836f",
        "child_en_name": "Dampness Removing Drugs"
    }, {
        "herb_cn_name": "\u5c71\u6148\u83c7",
        "herb_pinyin": "Shancigu",
        "herb_en_name": "Pseudobulbus Cremastrae Seu Pleiones",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5c71\u8c46\u6839",
        "herb_pinyin": "Shandougen",
        "herb_en_name": "Sophorae Tonkinensis Radix Et Rhizome",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5c71\u67f0",
        "herb_pinyin": "Shannai",
        "herb_en_name": "Kaempferiae Rhizoma",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u5c71\u836f",
        "herb_pinyin": "Shanyao",
        "herb_en_name": "Rhizoma Dioscoreae",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u5c71\u6942\u53f6",
        "herb_pinyin": "Shanzhaye",
        "herb_en_name": "Crataegi Folium",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u5c71\u8331\u8438",
        "herb_pinyin": "Shanzhuyu",
        "herb_en_name": "Cornus Officinalis Sieb. Et Zucc.",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u5546\u9646",
        "herb_pinyin": "Shanglu",
        "herb_en_name": "Phytolaccae Radix",
        "child_cn_name": "\u901a\u6c34\u836f",
        "child_en_name": "Drastic Purgatives"
    }, {
        "herb_cn_name": "\u86c7\u5e8a\u5b50",
        "herb_pinyin": "Shechuangzi",
        "herb_en_name": "Cnidii Fructus",
        "child_cn_name": "\u89e3\u6bd2\u6740\u866b\u71e5\u6e7f\u6b62\u75d2\u836f",
        "child_en_name": "Medicinal For Detoxification\u3001Parasiticide\u3001Drying Dampness And Relieving Itching"
    }, {
        "herb_cn_name": "\u5c04\u5e72",
        "herb_pinyin": "Shegan",
        "herb_en_name": "Belamcandae Rhizome",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u4f38\u7b4b\u8349",
        "herb_pinyin": "Shenjincao",
        "herb_en_name": "Rhizome Of Whiteback Greenbrier",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u5347\u9ebb",
        "herb_pinyin": "Shengma",
        "herb_en_name": "Cimicifugae Rhizoma",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u751f\u59dc",
        "herb_pinyin": "Shengjiang",
        "herb_en_name": "Zingiber Officinale Roscoe",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u5341\u5927\u529f\u52b3\u6839",
        "herb_pinyin": "Shidagonglaogen",
        "herb_en_name": "Mahoniae Eadix",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5341\u5927\u529f\u52b3\u53f6",
        "herb_pinyin": "Shidagonglaoye",
        "herb_en_name": "Mahoniae Folum",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u77f3\u83d6\u84b2",
        "herb_pinyin": "Shichangpu",
        "herb_en_name": "Acoritataninowii Rhizoma",
        "child_cn_name": "\u5f00\u7a8d\u836f",
        "child_en_name": "Resuscitative Stimulant; Resuscitative Medicinal"
    }, {
        "herb_cn_name": "\u77f3\u89c1\u7a7f",
        "herb_pinyin": "Shijianchuan",
        "herb_en_name": "Salviae Chinensis Herba",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u77f3\u69b4\u76ae",
        "herb_pinyin": "Shiliupi",
        "herb_en_name": "Granati Pericarpium",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u77f3\u4e0a\u67cf",
        "herb_pinyin": "Shishangbai",
        "herb_en_name": "Selaginella Doederleinii Hieron",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u77f3\u97e6",
        "herb_pinyin": "Shiwei",
        "herb_en_name": "Pyrrosiae Folium",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u4f7f\u541b\u5b50",
        "herb_pinyin": "Shijunzi",
        "herb_en_name": "Quisqualis Indica",
        "child_cn_name": "\u9a71\u866b\u836f",
        "child_en_name": "Antiparasitic Drugs"
    }, {
        "herb_cn_name": "\u67ff\u8482",
        "herb_pinyin": "Shidi",
        "herb_en_name": "Kaki Calyx",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u719f\u5730\u9ec4",
        "herb_pinyin": "Shudihuang",
        "herb_en_name": "Rehmanniae Radix Praeparata",
        "child_cn_name": "\u8865\u8840\u836f",
        "child_en_name": "Blood-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u9f20\u66f2\u8349",
        "herb_pinyin": "Shuqucao",
        "herb_en_name": "Gnaphalii Affinis Herba",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u6c34\u98de\u84df",
        "herb_pinyin": "Shuifeiji",
        "herb_en_name": "Silybum Marianum",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u6c34\u7ea2\u82b1\u5b50",
        "herb_pinyin": "Shuihonghuazi",
        "herb_en_name": "Polygoni Orientalis Fructus",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u56db\u5b63\u9752",
        "herb_pinyin": "Sijiqing",
        "herb_en_name": "Ilicis Purpureae Folium",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u677e\u82b1\u7c89",
        "herb_pinyin": "Songhuafen",
        "herb_en_name": "Pine Pollen",
        "child_cn_name": "\u6536\u655b\u6b62\u8840\u836f",
        "child_en_name": "Astringent Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u677e\u8282",
        "herb_pinyin": "Songjie",
        "herb_en_name": "Lignum Pini Nodi",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u677e\u5b50\u4ec1",
        "herb_pinyin": "Songziren",
        "herb_en_name": "Semen Pini Koraiensis",
        "child_cn_name": "\u6da6\u4e0b\u836f",
        "child_en_name": "Laxatives"
    }, {
        "herb_cn_name": "\u82cf\u5408\u9999",
        "herb_pinyin": "Suhexiang",
        "herb_en_name": "Styrax",
        "child_cn_name": "\u5f00\u7a8d\u836f",
        "child_en_name": "Resuscitative Stimulant; Resuscitative Medicinal"
    }, {
        "herb_cn_name": "\u9178\u67a3\u4ec1",
        "herb_pinyin": "Suanzaoren",
        "herb_en_name": "Ziziphi Spinosae Semen",
        "child_cn_name": "\u5b89\u795e\u836f",
        "child_en_name": "Tranguilizing Medicinal"
    }, {
        "herb_cn_name": "\u5a11\u7f57\u5b50",
        "herb_pinyin": "Suoluozi",
        "herb_en_name": "Semen Aesculi",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u592a\u5b50\u53c2",
        "herb_pinyin": "Taizishen",
        "herb_en_name": "Pseudostellariae Radix",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u6a80\u9999",
        "herb_pinyin": "Tanxiang",
        "herb_en_name": "Santalum Album L\uff0e",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u6843\u4ec1",
        "herb_pinyin": "Taoren",
        "herb_en_name": "Persicae Semen",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u5929\u51ac",
        "herb_pinyin": "Tiandong",
        "herb_en_name": "Asparagi Radix",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u5929\u82b1\u7c89",
        "herb_pinyin": "Tianhuafen",
        "herb_en_name": "Trichosanthis Radix",
        "child_cn_name": "\u6e05\u70ed\u6cfb\u706b\u836f",
        "child_en_name": "Fire Purging Drugs"
    }, {
        "herb_cn_name": "\u5929\u8475\u5b50",
        "herb_pinyin": "Tiankuizi",
        "herb_en_name": "Semiaquilegiae Radix",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u5929\u5357\u661f",
        "herb_pinyin": "Tiannanxing",
        "herb_en_name": "Arisaematis Rhizoma",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u5929\u5c71\u96ea\u83b2",
        "herb_pinyin": "Tianshanxuelian",
        "herb_en_name": "Saussureae Involucratae Herba",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u5929\u4ed9\u85e4",
        "herb_pinyin": "Tianxianteng",
        "herb_en_name": "Caulis Aristolochiae",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u5929\u4ed9\u5b50",
        "herb_pinyin": "Tianxianzi",
        "herb_en_name": "Hyoscyami Semen",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u5929\u7afa\u9ec4",
        "herb_pinyin": "Tianzhuhuang",
        "herb_en_name": "Bamusaeconcretiosilicea",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u751c\u74dc\u5b50",
        "herb_pinyin": "Tianguazi",
        "herb_en_name": "Melo Semen",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u94c1\u4e1d\u5a01\u7075\u4ed9",
        "herb_pinyin": "Tiesiweilingxian",
        "herb_en_name": "Smilax Scodinicaulis C.H. Wrisht?",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6e05\u70ed\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Heatclearing Medicinal"
    }, {
        "herb_cn_name": "\u94c1\u7ebf\u900f\u9aa8\u8349",
        "herb_pinyin": "Tiexiantougucao",
        "herb_en_name": "Herba Clematidis Aethusaefoliae",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u8476\u82c8\u5b50",
        "herb_pinyin": "Tinglizi",
        "herb_en_name": "Lepidii Semen Descurainiae Semen",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u901a\u8349",
        "herb_pinyin": "Tongcao",
        "herb_en_name": "Tetrapanacis Medulla",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u571f\u8d1d\u6bcd",
        "herb_pinyin": "Tubeimu",
        "herb_en_name": "Bolbostemae Paniculati Bulbus",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u571f\u832f\u82d3",
        "herb_pinyin": "Tufuling",
        "herb_en_name": "Smilacis Glabrae Rhixoma",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u571f\u8346\u76ae",
        "herb_pinyin": "Tujingpi",
        "herb_en_name": "Pseudolaricis Cortex",
        "child_cn_name": "\u89e3\u6bd2\u6740\u866b\u71e5\u6e7f\u6b62\u75d2\u836f",
        "child_en_name": "Medicinal For Detoxification\u3001Parasiticide\u3001Drying Dampness And Relieving Itching"
    }, {
        "herb_cn_name": "\u83df\u4e1d\u5b50",
        "herb_pinyin": "Tusizi",
        "herb_en_name": "Cuscutae Semen",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u74e6\u695e\u5b50",
        "herb_pinyin": "Waleng",
        "herb_en_name": "Arcae Concha",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u74e6\u677e",
        "herb_pinyin": "Wasong",
        "herb_en_name": "Cotyledon Fimbriata Turcz.",
        "child_cn_name": "\u6e05\u70ed\u51c9\u8840\u836f",
        "child_en_name": "Heat Clearing Blood Cooling Drugs"
    }, {
        "herb_cn_name": "\u738b\u4e0d\u7559\u884c",
        "herb_pinyin": "Wangbuliuxing",
        "herb_en_name": "Vaccariae Semen",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u5a01\u7075\u4ed9",
        "herb_pinyin": "Weilingxian",
        "herb_en_name": "Radix Clematidis",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u59d4\u9675\u83dc",
        "herb_pinyin": "Weilingcai",
        "herb_en_name": "Potentillae Chinensis Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u4e4c\u655b\u8393",
        "herb_pinyin": "Wulianmei",
        "herb_en_name": "Cayratiae Japonicae Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u4e4c\u6885",
        "herb_pinyin": "Wumei",
        "herb_en_name": "Mume Fructus",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u4e4c\u836f",
        "herb_pinyin": "Wuyao",
        "herb_en_name": "Linderae Radix",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u65e0\u60a3\u5b50",
        "herb_pinyin": "Wuhuanzi",
        "herb_en_name": "Sapindi Mukorossi Semen",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u65e0\u60a3\u5b50\u76ae",
        "herb_pinyin": "Wuhuanzipi",
        "herb_en_name": "Sapindi Mukorossiperic Arpium",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u5434\u8331\u8438",
        "herb_pinyin": "Wuzhuyu",
        "herb_en_name": "Evodiae Fructus",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u68a7\u6850\u5b50",
        "herb_pinyin": "Wutongzi",
        "herb_en_name": "Semen Firmianae",
        "child_cn_name": "\u6d88\u98df\u836f",
        "child_en_name": "Digestants"
    }, {
        "herb_cn_name": "\u4e94\u500d\u5b50",
        "herb_pinyin": "Wubeizi",
        "herb_en_name": "Galla Chinensis",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u897f\u6cb3\u67f3",
        "herb_pinyin": "Xiheliu",
        "herb_en_name": "Tamaricis Cacumen",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u897f\u7ea2\u82b1",
        "herb_pinyin": "Xihonghua",
        "herb_en_name": "Croci Stigma",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u897f\u6d0b\u53c2",
        "herb_pinyin": "Xiyangshen",
        "herb_en_name": "Panacis Quinquefolii Radix",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u8c68\u83b6\u8349",
        "herb_pinyin": "Xixiancao",
        "herb_en_name": "Siegesbeckiae Herba",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6e05\u70ed\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Heatclearing Medicinal"
    }, {
        "herb_cn_name": "\u7ec6\u8f9b",
        "herb_pinyin": "Xixin",
        "herb_en_name": "Asari Radix Et Rhizoma",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u590f\u67af\u8349",
        "herb_pinyin": "Xiakucao",
        "herb_en_name": "Prunellae Spica",
        "child_cn_name": "\u6e05\u70ed\u6cfb\u706b\u836f",
        "child_en_name": "Fire Purging Drugs"
    }, {
        "herb_cn_name": "\u590f\u5929\u65e0",
        "herb_pinyin": "Xiatianwu",
        "herb_en_name": "Corydalis Decumbens(Thunb.)Pers.",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6e05\u70ed\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Heatclearing Medicinal"
    }, {
        "herb_cn_name": "\u4ed9\u9e64\u8349",
        "herb_pinyin": "Xianhecao",
        "herb_en_name": "Agrimonia Eupatoria",
        "child_cn_name": "\u6536\u655b\u6b62\u8840\u836f",
        "child_en_name": "Astringent Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u4ed9\u8305",
        "herb_pinyin": "Xianmao",
        "herb_en_name": "Curculiginis Rhizome",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u4ed9\u6843\u8349",
        "herb_pinyin": "Xiantaocao",
        "herb_en_name": "Veronicae Peregrinae Herba",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u76f8\u601d\u5b50",
        "herb_pinyin": "Xiangsizi",
        "herb_en_name": "Abrus Precatorius L.",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u9999\u9644",
        "herb_pinyin": "Xiangfu",
        "herb_en_name": "Cyperi Rhizoma",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u9999\u52a0\u76ae",
        "herb_pinyin": "Xiangjiapi",
        "herb_en_name": "Cortex Periplocae Radicis",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u9999\u8305",
        "herb_pinyin": "Xiangmao",
        "herb_en_name": "Cymbopon Citratus(D C.) Stapf",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u9999\u85b7",
        "herb_pinyin": "Xiangru",
        "herb_en_name": "Moslae Herba",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u9999\u6a7c",
        "herb_pinyin": "Xiangyuan",
        "herb_en_name": "Citri Fructus",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u5c0f\u8334\u9999",
        "herb_pinyin": "Xiaohuixiang",
        "herb_en_name": "Foeniculi Fructus",
        "child_cn_name": "\u6e29\u91cc\u836f",
        "child_en_name": "Warming Interior Drugs"
    }, {
        "herb_cn_name": "\u5c0f\u84df",
        "herb_pinyin": "Xiaoji",
        "herb_en_name": "Herba Cirsii",
        "child_cn_name": "\u51c9\u8840\u6b62\u8840\u836f",
        "child_en_name": "Blood-Cooling Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u5c0f\u901a\u8349",
        "herb_pinyin": "Xiaotongcao",
        "herb_en_name": "Stachyurimedulla Helwingiaemedulla",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u85a4\u767d",
        "herb_pinyin": "Xiebai",
        "herb_en_name": "Allium Azureum Ledeb.",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u8f9b\u5937",
        "herb_pinyin": "Xinyi",
        "herb_en_name": "Magnoliae Flos",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u5f90\u957f\u537f",
        "herb_pinyin": "Xuchangqing",
        "herb_en_name": "Radix Cynanchi Paniculati",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u7eed\u65ad",
        "herb_pinyin": "Xuduan",
        "herb_en_name": "Dipsaci Radix",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u8431\u8349\u6839",
        "herb_pinyin": "Xuancaogen",
        "herb_en_name": "Hemerocallis Radix",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u7384\u53c2",
        "herb_pinyin": "Xuanshen",
        "herb_en_name": "Figwort Root",
        "child_cn_name": "\u6e05\u70ed\u51c9\u8840\u836f",
        "child_en_name": "Heat Clearing Blood Cooling Drugs"
    }, {
        "herb_cn_name": "\u65cb\u8986\u82b1",
        "herb_pinyin": "Xuanfuhua",
        "herb_en_name": "Inulae Flos",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u5bfb\u9aa8\u98ce",
        "herb_pinyin": "Xungufeng",
        "herb_en_name": "Rhizoma Seu Herba Aristolochiae Mollissimae",
        "child_cn_name": "\u795b\u98ce\u6e7f\u6563\u5bd2\u836f",
        "child_en_name": "Wind-Dampnessdispelling And Colddispersing Medicinal"
    }, {
        "herb_cn_name": "\u9e26\u80c6\u5b50",
        "herb_pinyin": "Yadanzi",
        "herb_en_name": "Bruceae Fructus",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u9e2d\u8dd6\u8349",
        "herb_pinyin": "Yazhicao",
        "herb_en_name": "Commelinae Herba",
        "child_cn_name": "\u6e05\u70ed\u6cfb\u706b\u836f",
        "child_en_name": "Fire Purging Drugs"
    }, {
        "herb_cn_name": "\u4e9a\u9ebb\u5b50",
        "herb_pinyin": "Yamazi",
        "herb_en_name": "Semen Lini",
        "child_cn_name": "\u6da6\u4e0b\u836f",
        "child_en_name": "Laxatives"
    }, {
        "herb_cn_name": "\u5ef6\u80e1\u7d22",
        "herb_pinyin": "Yanhusuo",
        "herb_en_name": "Corydalis Rhizoma",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u6d0b\u91d1\u82b1",
        "herb_pinyin": "Yangjinhua",
        "herb_en_name": "Daturae Flos",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u91ce\u83ca\u82b1",
        "herb_pinyin": "Yejuhua",
        "herb_en_name": "Chrysanthemi Indici Flos",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u4e00\u679d\u9ec4\u82b1",
        "herb_pinyin": "Yizhihuanghua",
        "herb_en_name": "Solidaginis Herba",
        "child_cn_name": "\u8f9b\u51c9\u89e3\u8868\u836f",
        "child_en_name": "Pungent Cool Diaphoretics"
    }, {
        "herb_cn_name": "\u4f0a\u8d1d\u6bcd",
        "herb_pinyin": "Yibeimu",
        "herb_en_name": "Fritillariae Pallidiflorae Bulbus",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u76ca\u6bcd\u8349",
        "herb_pinyin": "Yimucao",
        "herb_en_name": "Leonuri Herba",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u76ca\u667a",
        "herb_pinyin": "Yizhi",
        "herb_en_name": "Alpiniae Oxyphyliae Fructus",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u858f\u82e1\u4ec1",
        "herb_pinyin": "Yiyiren",
        "herb_en_name": "Coicis Semen",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u8335\u9648",
        "herb_pinyin": "Yinchen",
        "herb_en_name": "Artemisiae Scopariae Herba",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u94f6\u67f4\u80e1",
        "herb_pinyin": "Yinchaihu",
        "herb_en_name": "Gypsophila Licentiana Hand.-Mazz.",
        "child_cn_name": "\u6e05\u865a\u70ed\u836f",
        "child_en_name": "Asthenic Heat Dispelling Drugs"
    }, {
        "herb_cn_name": "\u94f6\u674f\u53f6",
        "herb_pinyin": "Yinxingye",
        "herb_en_name": "Ginkgo Folium",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u6deb\u7f8a\u85ff",
        "herb_pinyin": "Yinyanghuo",
        "herb_en_name": "Epimrdii Herba",
        "child_cn_name": "\u8865\u9633\u836f",
        "child_en_name": "Yang Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u7f42\u7c9f\u58f3",
        "herb_pinyin": "Yingsuke",
        "herb_en_name": "Papaveris Pericarpium",
        "child_cn_name": "\u6536\u6da9\u836f",
        "child_en_name": "Astringent Medicinal"
    }, {
        "herb_cn_name": "\u4f59\u7518\u5b50",
        "herb_pinyin": "Yuganzi",
        "herb_en_name": "Phyllanthi Fructus",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u9c7c\u8165\u8349",
        "herb_pinyin": "Yuxingcao",
        "herb_en_name": "Houttuyniae Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u79b9\u5dde\u6f0f\u82a6",
        "herb_pinyin": "Yuzhouloulu",
        "herb_en_name": "Echinopsis Radix",
        "child_cn_name": "\u62d4\u6bd2\u5316\u8150\u751f\u808c\u836f",
        "child_en_name": "External Medicinal (Draw Out Toxin, Resolve Putridity)"
    }, {
        "herb_cn_name": "\u7389\u7c73\u987b",
        "herb_pinyin": "Yumixu",
        "herb_en_name": "Maydis Seigma",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u7389\u7af9",
        "herb_pinyin": "Yuzhu",
        "herb_en_name": "Polygonati Odorati Rhizoma",
        "child_cn_name": "\u8865\u9634\u836f",
        "child_en_name": "Yin-Tonifying Medicinal"
    }, {
        "herb_cn_name": "\u90c1\u91d1",
        "herb_pinyin": "Yujin",
        "herb_en_name": "Curcumae Radix",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u90c1\u674e\u4ec1",
        "herb_pinyin": "Yuliren",
        "herb_en_name": "Semen Pruni",
        "child_cn_name": "\u6da6\u4e0b\u836f",
        "child_en_name": "Laxatives"
    }, {
        "herb_cn_name": "\u9884\u77e5\u5b50",
        "herb_pinyin": "Yuzhizi",
        "herb_en_name": "Akebiae Frucyus",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u82ab\u82b1",
        "herb_pinyin": "Yuanhua",
        "herb_en_name": "Flos Genkwa",
        "child_cn_name": "\u901a\u6c34\u836f",
        "child_en_name": "Drastic Purgatives"
    }, {
        "herb_cn_name": "\u82ab\u837d",
        "herb_pinyin": "Yuansui",
        "herb_en_name": "Coriandri Sativi Herba",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u6708\u5b63\u82b1",
        "herb_pinyin": "Yuejihua",
        "herb_en_name": "Mori Cortex",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u4e91\u829d",
        "herb_pinyin": "Yunzhi",
        "herb_en_name": "Coriolus",
        "child_cn_name": "\u62d4\u6bd2\u5316\u8150\u751f\u808c\u836f",
        "child_en_name": "External Medicinal (Draw Out Toxin, Resolve Putridity)"
    }, {
        "herb_cn_name": "\u7682\u835a\u5b50",
        "herb_pinyin": "Zaojiazi",
        "herb_en_name": "Gleditsiae Sinensis Semen",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u7682\u89d2\u523a",
        "herb_pinyin": "Zaojiaoci",
        "herb_en_name": "Gleditsiae Spina",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u6cfd\u5170",
        "herb_pinyin": "Zelan",
        "herb_en_name": "Lycopi Herba",
        "child_cn_name": "\u6d3b\u8840\u795b\u7600\u836f",
        "child_en_name": "Blood Activating Stasis Removing Drugs"
    }, {
        "herb_cn_name": "\u6cfd\u6f06",
        "herb_pinyin": "Zeqi",
        "herb_en_name": "Euphorbiae Helioscopiae Herba",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u6cfd\u6cfb",
        "herb_pinyin": "Zexie",
        "herb_en_name": "Alisma Orientale (Sam.) Juz.",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u6d59\u8d1d\u6bcd",
        "herb_pinyin": "Zhebeimu",
        "herb_en_name": "Fritillariae Thunbrgii Bulbus",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u77e5\u6bcd",
        "herb_pinyin": "Zhimu",
        "herb_en_name": "Anemarrhenae Rhizoma",
        "child_cn_name": "\u6e05\u70ed\u6cfb\u706b\u836f",
        "child_en_name": "Fire Purging Drugs"
    }, {
        "herb_cn_name": "\u6800\u5b50",
        "herb_pinyin": "Zhizi",
        "herb_en_name": "Gardeniae Fructus",
        "child_cn_name": "\u6e05\u70ed\u6cfb\u706b\u836f",
        "child_en_name": "Fire Purging Drugs"
    }, {
        "herb_cn_name": "\u67b3\u6907\u5b50",
        "herb_pinyin": "Zhijuzi",
        "herb_en_name": "Hoveniae Dulcis Semen",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u67b3\u58f3",
        "herb_pinyin": "Zhike",
        "herb_en_name": "Aurantii Fructus",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u67b3\u5b9e",
        "herb_pinyin": "Zhishi",
        "herb_en_name": "Aurantii Fructus Immaturus",
        "child_cn_name": "\u7406\u6c14\u836f",
        "child_en_name": "Qi Regulating Drugs"
    }, {
        "herb_cn_name": "\u80bf\u8282\u98ce",
        "herb_pinyin": "Zhongjiefeng",
        "herb_en_name": "Herba Sarcandrae",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u732a\u82d3",
        "herb_pinyin": "Zhuling",
        "herb_en_name": "Polyporus Umbellatus(Pers)Fr.",
        "child_cn_name": "\u5229\u6c34\u6e17\u6e7f\u836f",
        "child_en_name": "Diuretic Dampness Excreting Drugs"
    }, {
        "herb_cn_name": "\u732a\u7259\u7682",
        "herb_pinyin": "Zhuyazao",
        "herb_en_name": "Gleditsiae Fructus Abnormalis",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u7af9\u8282\u53c2",
        "herb_pinyin": "Zhujieshen",
        "herb_en_name": "Panacis Japonici Rhizoma",
        "child_cn_name": "\u8865\u6c14\u836f",
        "child_en_name": "Qi Reinforcing Drugs"
    }, {
        "herb_cn_name": "\u7af9\u6ca5",
        "herb_pinyin": "Zhuli",
        "herb_en_name": "Bomboo Juice",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u82ce\u9ebb\u6839",
        "herb_pinyin": "Zhumagen",
        "herb_en_name": "Boehmeriae Rhizoma Et Radix",
        "child_cn_name": "\u51c9\u8840\u6b62\u8840\u836f",
        "child_en_name": "Blood-Cooling Hemostatic Medicinal"
    }, {
        "herb_cn_name": "\u7d2b\u8349",
        "herb_pinyin": "Zicao",
        "herb_en_name": "Lithospermum Erythrorhizon",
        "child_cn_name": "\u6e05\u70ed\u51c9\u8840\u836f",
        "child_en_name": "Heat Clearing Blood Cooling Drugs"
    }, {
        "herb_cn_name": "\u7d2b\u82b1\u5730\u4e01",
        "herb_pinyin": "Zihuadiding",
        "herb_en_name": "Violsse Herba",
        "child_cn_name": "\u6e05\u70ed\u89e3\u6bd2\u836f",
        "child_en_name": "Antipyretic Detoxicate Drugs"
    }, {
        "herb_cn_name": "\u7d2b\u82b1\u524d\u80e1",
        "herb_pinyin": "Zihuaqianhu",
        "herb_en_name": "Peucedanidecursivi Radix",
        "child_cn_name": "\u5316\u75f0\u836f",
        "child_en_name": "Phlegresolving Medicine"
    }, {
        "herb_cn_name": "\u7d2b\u82cf",
        "herb_pinyin": "Zisu",
        "herb_en_name": "Perilla Frutescens",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u7d2b\u82cf\u5b50",
        "herb_pinyin": "Zisuzi",
        "herb_en_name": "Perillae Fructus",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u7d2b\u83c0",
        "herb_pinyin": "Ziwan",
        "herb_en_name": "Asteris Radix Et Rhizoma",
        "child_cn_name": "\u6b62\u54b3\u5e73\u5598\u836f",
        "child_en_name": "Antitussive Antiasthmetics"
    }, {
        "herb_cn_name": "\u845b\u6839",
        "herb_pinyin": "Gegen",
        "herb_en_name": "Radix Puerariae",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u6d77\u53c2",
        "herb_pinyin": "Haishen",
        "herb_en_name": "Sea Cucumber",
        "child_cn_name": "\u5176\u5b83",
        "child_en_name": "Others"
    }, {
        "herb_cn_name": "\u706f\u76cf\u7ec6\u8f9b",
        "herb_pinyin": "Dengzhanxixin",
        "herb_en_name": "Erigeron Breviscapus",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }, {
        "herb_cn_name": "\u84bf\u672c",
        "herb_pinyin": "Haoben",
        "herb_en_name": "Radix et Rhizoma Ligustici Chinesis",
        "child_cn_name": "\u8f9b\u6e29\u89e3\u8868\u836f",
        "child_en_name": "Pungent-Warm Exterior-Releasing Medicinal"
    }]

decoded_data = json.loads(json.dumps(data))

# 创建DataFrame并保存
df = pd.DataFrame(decoded_data)
df.to_excel('herb_data.xlsx', index=False, engine='openpyxl')

print("Excel文件已生成！")
print(df)