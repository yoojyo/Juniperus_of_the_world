#!/usr/bin/env python
import re, sys
if len(sys.argv) != 3:
    print("Usage: <script> <inphylip> <outphylip>")
    print("ind.info: old_name new_name")
    exit()

k = re.compile("\s+")
dic = {"9A":"J_angosturana", "10A":"J_angosturana", "13A":"J_arizonica", "14A":"J_arizonica", "17A":"J_ashei", "18A":"J_ashei", "22A":"J_barbadensis", "23A":"J_barbadensis", "25A":"J_lucayana", "27A":"J_lucayana", "29A":"J_bermudiana", "30A":"J_bermudiana", "32A":"J_blancoi", "33A":"J_blancoi", "35A":"J_huehuentensis", "36A":"J_huehuentensis", "38A":"J_mucronata", "39A":"J_mucronata", "41A":"J_brevifolia", "42A":"J_brevifolia", "46A":"J_californica", "47A":"J_californica", "49A":"J_carinata", "50A":"J_carinata", "52A":"J_cedrus", "55A":"J_cedrus", "56A":"J_chinensis", "58A":"J_chinensis", "60A":"J_procumbens", "62A":"J_sargentii", "63A":"J_sargentii", "64A":"J_coahuilensis", "66A":"J_coahuilensis", "68A":"J_comitana", "69A":"J_comitana", "72A":"J_communis", "73A":"J_communis", "74A":"J_charlottensis", "75A":"J_charlottensis", "78A":"J_depressa", "79A":"J_depressa", "80A":"J_hemispherica", "81A":"J_hemispherica", "83A":"J_kamchatkensis", "85A":"J_kelleyi", "86A":"J_kelleyi", "87A":"J_megistocarpa",  "88A":"J_megistocarpa", "91A":"J_nipponica", "92A":"J_oblonga", "94A":"J_oblonga", "97A":"J_saxatilis", "101A":"J_convallium", "103A":"J_convallium", "105A":"J_coxii", "107A":"J_coxii", "108A":"J_arenaria", "109A":"J_arenaria", "111A":"J_davurica", "112A":"J_davurica", "113A":"J_mongolensis", "114A":"J_mongolensis", "116A":"J_deltoides", "117A":"J_deltoides", "121A":"J_spilinanus", "125A":"J_deppeana", "127A":"J_gamboana", "128A":"J_gamboana", "131A":"J_patoniana", "132A":"J_patoniana", "133A":"J_robusta", "134A":"J_robusta", "138A":"J_sperryi", "140A":"J_zacatacensis", "143A":"J_drupacea", "149A":"J_durangensis", "151A":"J_topiensis", "152A":"J_topiensis", "155A":"J_erectopatens", "156A":"J_erectopatens", "157A":"J_excelsa", "162A":"J_fargesii", "163A":"J_fargesii", "165A":"J_flaccida", "166A":"J_flaccida", "169A":"J_foetidissima", "170A":"J_foetidissima", "173A":"J_formosana", "175A":"J_formosana", "178A":"J_gracilior", "179A":"J_gracilior", "181A":"J_ekmanii", "182A":"J_ekmanii", "183A":"J_saxicola", "184A":"J_saxicola", "185A":"J_urbaniana", "187A":"J_urbaniana", "189A":"J_grandis", "190A":"J_grandis", "194A":"J_horizontalis", "195A":"J_horizontalis", "197A":"J_caespitosa", "198A":"J_caespitosa", "201A":"J_indica", "202A":"J_indica", "203A":"J_jackii", "205A":"J_jackii", "207A":"J_jaliscana", "213A":"J_komarovii", "214A":"J_komarovii", "217A":"J_macrocarpa", "219A":"J_maderensis", "220A":"J_maderensis", "224A":"J_mairei", "225A":"J_mairei", "226A":"J_maritima", "227A":"J_maritima", "233A":"J_martinezii", "234A":"J_microsperma", "237A":"J_microsperma", "239A":"J_monosperma", "240A":"J_monosperma", "242A":"J_monticola", "243A":"J_monticola", "246A":"J_compacta", "249A":"J_morrisonicola", "251A":"J_navicularis", "252A":"J_navicularis", "256A":"J_occidentalis", "257A":"J_occidentalis", "259A":"J_osteosperma", "260A":"J_osteosperma", "264A":"J_ovata", "267A":"J_oxycedrus", "270A":"J_badia", "271A":"J_badia", "274A":"J_phoenicea", "275A":"J_phoenicea", "277A":"J_pinchotii", "281A":"J_pingii", "282A":"J_pingii", "283A":"J_pingii", "286A":"J_poblana", "287A":"J_poblana", "289A":"J_decurrens", "292A":"J_polycarpos", "293A":"J_polycarpos", "295A":"J_turcomanica", "297A":"J_turcomanica", "298A":"J_procera", "299A":"J_procera", "302A":"J_przewalskii", "303A":"J_przewalskii", "306A":"J_pseudosabina", "307A":"J_pseudosabina", "310A":"J_recurva", "311A":"J_recurva", "314A":"J_rigida", "315A":"J_rigida", "317A":"J_conferta", "318A":"J_conferta", "321A":"J_rushforthiana", "322A":"J_rushforthiana", "324A":"J_sabina", "326A":"J_sabina", "328A":"J_balkanensis", "329A":"J_balkanensis", "332A":"J_saltillensis", "333A":"J_saltillensis", "337A":"J_saltuaria", "339A":"J_saltuaria", "341A":"J_scopulorum", "342A":"J_scopulorum", "345A":"J_jarkendensis", "347A":"J_semiglobosa", "349A":"J_semiglobosa", "351A":"J_talassica", "352A":"J_talassica", "356A":"J_seravschanica", "357A":"J_seravschanica", "358A":"J_squamata", "359A":"J_squamata", "362A":"J_wilsonii", "363A":"J_wilsonii", "364A":"J_standleyi", "368A":"J_taxifolia", "369A":"J_taxifolia", "371A":"J_lutchuensis", "374A":"J_thurifera", "375A":"J_thurifera", "376A":"J_africana", "378A":"J_africana", "380A":"J_tibetica", "381A":"J_tibetica", "383A":"J_taiwanensis", "386A":"J_tsukusiensis", "387A":"J_tsukusiensis", "391A":"J_turbinata", "393A":"J_uncinata", "395A":"J_uncinata", "397A":"J_virginiana", "398A":"J_virginiana", "402A":"J_silicicola", "403A":"J_silicicola", "406A":"J_zanonii", "407A":"J_zanonii", "501A":"J_gaussenii", "H19A":"H_forbesii", "L05A":"Cal_decurrens", "L09A":"Ch_obtusa", "L10A":"Ch_pisifera", "L16A":"F_hodginsii", "L32A":"T_plicata", "L34A":"Thujopsis_dolabrata"}


with open(sys.argv[2], "w") as outfile:
    with open(sys.argv[1]) as infile:
        for line in infile:
            l = k.split(line)
            if l[0] in dic.keys():
                name = dic[l[0]]
                #seq = l[1]
                line = line.replace(l[0], name)
                #outfile.write(name + " "*(30-len(name)) + seq + "\n")
                outfile.write(line)
            else:
                outfile.write(line)



        
