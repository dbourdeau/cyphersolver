# hosius1560 work2: swarm results (26 December 2026)

Scores are the final objective per figure (n-gram log-prob + 2.0 per letter, minus N x KL from Latin letter
frequencies, minus 3 per triple repeat), so real and control runs of one row are comparable; rows are not
comparable with each other. "beats" = real above every one of the 5 shuffled-figure controls. "ppl" = plain
per-letter n-gram score of the real output (real Latin about -1.5 to -2.0, nonsense below -2.5).

| run | real | 5 controls | beats | margin | ppl | output (start) |
|---|---|---|---|---|---|---|
| b1_flexcol_bare_n6 | -0.066 | -0.090, -0.065, -0.064, -0.055, -0.038 | no | -0.028 | -1.8 | .s.eali.ussumego.sedho.minec.olumfacta.r.unt.s.e.d.ea.sedete.raemi.n.. |
| b1_flexcol_grp_n6 | -0.243 | -0.220, -0.214, -0.199, -0.182, -0.182 | no | -0.061 | -2.611 | ./s.tcu./tsicumip.sier/ie/a./m/s/ui/eu./aeomne/ere.p.oti/.a/i./i.d.i/e |
| b1_flexcol_grp_none | -0.031 | -0.019, -0.017, -0.013, -0.009, -0.002 | no | -0.029 | -2.551 | i/tiessi/nttualdehaec/u/ei/ae/t/u/ir/emuale/oaegotes/i/ei/eius/ihaec/u |
| b1_flexcol_nom_n0 | -0.096 | -0.112, -0.107, -0.107, -0.092, -0.088 | no | -0.008 | -2.547 | i/ms.uaui/.iceroattua.e/euares./ec.ipiano./aiis/.ima.g/eiu/roetia.m/s. |
| b1_flexcol_nom_n6 | -0.098 | -0.161, -0.155, -0.155, -0.138, -0.135 | yes | 0.037 | -2.338 | ./e.ieci./eualetuid.eme/uirtun/sle.c.tum/i.o.i/e.iams/e.i/etsi.m../.ie |
| b1_flexcol_nom_n8 | -0.110 | -0.148, -0.143, -0.112, -0.110, -0.056 | no | -0.054 | -2.507 | i/a.in.ci/ra.u.i.puta.nt/sr.ede/.a.nmodoue/uius/eia.nou/ts/i.oesset/iu |
| b1_flexmei_grp_n6 | -0.371 | -0.423, -0.406, -0.400, -0.382, -0.346 | no | -0.025 | -2.756 | ./r.uiue./netuoluae.etia/r/e./oe/r/t/ie./muale/oeti.b.iiam/.e/u./u.r.u |
| b1_flexmei_nom_n0 | -0.294 | -0.336, -0.321, -0.299, -0.294, -0.286 | no | -0.008 | -2.623 | u/mt.eeiu/.amnesa.dmi.n/oiest./pei.usreb./itat/.umi../nui/eearit.c/t.i |
| b1_flexmei_nom_n6 | -0.323 | -0.412, -0.409, -0.388, -0.328, -0.318 | no | -0.005 | -2.861 | ./c.tio./ouid.erae.cuma/esense/iuit.au.tpe/u.ui.u/e.uiuer/n.u/eiamu.t. |
| b1_flexmei_nom_none | -0.202 | -0.251, -0.241, -0.232, -0.220, -0.167 | no | -0.035 | -2.598 | e/mueni/eeumnouisutmec/saprae/omredeas./aequ/etoria/iit/aiususe/upa.ul |
| b1_pairhom_nom_n0 | -0.136 | -0.147, -0.135, -0.109, -0.094, -0.087 | no | -0.049 | -2.98 | ./uscu/oiceterit/smen/oieuel/aas/rit/tr/iesse/smeumquide./leuca. |
| b1_pairhom_nom_n6 | -0.170 | -0.192, -0.180, -0.113, -0.106, -0.103 | no | -0.067 | -2.665 | iai./uietadiun./iump./suntra/ee/lun./e./teia/auiscommos/erita |
| b1_poly_bare_x0y0 | -0.098 | -0.200, -0.151, -0.145, -0.144, -0.043 | no | -0.055 | -1.96 | etrem.ihas.darmihicumunepro.quodneinprim.agnamhicub.itro.supellud.enos |
| b1_poly_grp_x0y0 | -0.194 | -0.200, -0.198, -0.195, -0.191, -0.161 | no | -0.033 | -2.673 | u/idue.rbis/.niretotamexquide.mc/en/au/ta/it/te/.iu/aiebrach./rire.sci |
| b1_poly_nom | -0.127 | -0.213, -0.182, -0.180, -0.168, -0.147 | yes | 0.02 | -2.716 | e/notu.osne/.mnquoscribirenou.ii/lnuscrip./oaob.tinessim./deumtu/.enqu |
| b1_poly_nom_it | -0.148 | -0.236, -0.226, -0.209, -0.202, -0.200 | yes | 0.052 | -2.319 | e/iaer.zbis/.ltacauanoconsipr.of/niquanom./piac.hdieuuol./rerwer/.eipr |
| b2_flexcol_nom_n6_seed2 | -0.155 | -0.150, -0.134, -0.125, -0.106, -0.086 | no | -0.069 | -2.904 | ./n.dum./iaturbem.nego/aeerati/tti.c.osi/e.s.e/i.etia/m.e/rmt.ei../.ei |
| b3_flexcol_bareT_n6 | -0.049 | -0.097, -0.089, -0.088, -0.076, -0.066 | yes | 0.017 | -1.735 | .ien.tem.cumesser.umdiel.erentu.resapient.iu.sco.m.m.ea.ei.ntumf.uitar |
| b3_flexcol_bare_n0 | -0.020 | -0.026, -0.013, -0.003, 0.012, 0.014 | no | -0.034 | -1.769 | slu.dt.esteannioau.cuniaesau.temuni.asu.ntque.cuiuiuer.isu.mantiaper.g |
| b3_flexcol_nom_n6_it | -0.170 | -0.229, -0.217, -0.202, -0.193, -0.185 | yes | 0.015 | -2.335 | ./s.nic./ermitdas.safu/ratode/iein.ue.che/a.i.a/e.eint/l.e/aehe.n../.a |
| b3_flexcol_nom_n6_la | -0.168 | -0.203, -0.202, -0.177, -0.172, -0.144 | no | -0.024 | -2.27 | ./s.eof./inmorequ.amin/iearti/ist.o.dem/e.l.e/i.stu/ee.a/ueui.t../.ta. |
| b3_flexcol_nom_n6_nosingles | -0.699 | -0.873, -0.785, -0.779, -0.751, -0.748 | yes | 0.049 | -2.772 | ./i.si../timmul..isa/eper./li..n.qu./..c../..ist/a../mie.s../.sp..iron |
| b3_flexcol_nom_n6_o5 | -0.170 | -0.206, -0.161, -0.152, -0.125, -0.105 | no | -0.065 | -3.027 | ./ei.sne./aieiunioaut.emau/maiora/ieis.t.ico/u.ui.u/a.eman/u.e/utoe.s. |
| b3_flexmei_bare_n6 | -0.341 | -0.423, -0.386, -0.367, -0.358, -0.315 | no | -0.026 | -1.97 | .m.ai..amnasinu.itiidu.smeaq.u.asipote.r.si....a.d...itinal.ia.ri.ae.. |
| b3_pairhom_bare_n6 | -0.013 | -0.024, -0.013, 0.002, 0.025, 0.114 | no | -0.127 | -1.849 | uoadteannuuoluntpossetaretassitumetrareutoenimremunicunicaese. |
| b3_poly_bareT_x0y0 | -0.132 | -0.213, -0.185, -0.167, -0.152, -0.091 | no | -0.041 | -2.008 | r.eopra.ecni.mnesedetusutines.quamfietbenea.bitosdefug.enes.iuoillum.l |
| b3_poly_bare_zl | -0.205 | -0.289, -0.258, -0.255, -0.242, -0.236 | yes | 0.031 | -2.161 | ositquidstuprimiciaemegosiqueempatiariinustasmciaefuisimutehocdeputant |
| b3_poly_nom_la | -0.190 | -0.212, -0.211, -0.209, -0.206, -0.143 | no | -0.047 | -2.408 | e/aoen.oste/.mtfluxurincretud.ic/ransfrig./uton.ecaessim./lelmen/.eaud |
| b3_poly_nom_o5 | -0.189 | -0.197, -0.196, -0.148, -0.138, -0.130 | no | -0.059 | -3.112 | e/aien.imte/.qainimisunusetin.uo/stnhisuc./rtin.eodemmul./nenleg/.etrn |
| b4_flexcol_bareT_n6_block4 | -0.095 | -0.079, -0.074, -0.058, -0.058, -0.051 | no | -0.044 | -1.815 | .rt.imu.ltimeacc.usesta.mursc.riumperse.d.ubin.o.s.t.i.tiniss.umuar.i. |
| b4_flexcol_bareT_n6_seed2 | -0.044 | -0.084, -0.079, -0.073, -0.071, -0.064 | yes | 0.02 | -1.714 | .ees.tmi.hiamnon.stion.emesti.mreconst.r.ibii.t.a.n.t.iaqueut.poli.t.. |
| b4_flexcol_nom_n6_it_seed2 | -0.191 | -0.233, -0.232, -0.202, -0.189, -0.142 | no | -0.049 | -2.37 | ./a.iinu./duecchia.uers/nichei/ear.t.eco/i.l.i/i.uerl/s.u/emtu.r../.ii |
| b4_flexcol_nom_n6_nos_seed2 | -0.691 | -0.692, -0.672, -0.670, -0.637, -0.574 | no | -0.117 | -2.971 | ./e.so../teeind..esu/iaep./ni..r.et./..u../..esl/u../imi.s../.sa..epra |
| b4_poly_nom_block4 | -0.127 | -0.179, -0.177, -0.176, -0.159, -0.142 | yes | 0.015 | -2.716 | e/notu.osne/.mnquoscribirenou.ii/lnuscrip./oaob.tinessim./deumtu/.enqu |
| b4_poly_nom_it_block4 | -0.148 | -0.225, -0.215, -0.185, -0.179, -0.164 | yes | 0.016 | -2.319 | e/iaer.zbis/.ltacauanoconsipr.of/niquanom./piac.hdieuuol./rerwer/.eipr |
| b4_poly_nom_it_seed2 | -0.110 | -0.240, -0.228, -0.179, -0.179, -0.168 | yes | 0.058 | -2.082 | e/rson.abge/.dranslatichteuac.hi/mrclatif./auan.oquellid./cenden/.ersc |
| b4_poly_nom_seed2 | -0.154 | -0.168, -0.155, -0.143, -0.137, -0.128 | no | -0.026 | -2.505 | e/taes.alte/.dtibifamusumetis.qu/moblicur./atis.nupellud./sgsdes/.etib |
| b4_poly_nom_seed3 | -0.129 | -0.222, -0.176, -0.146, -0.144, -0.127 | no | -0.002 | -2.483 | e/tien.imre/.loinimisquascrin.fa/srumidag./ioin.patemmax./uculen/.eoin |
| b5_poly_bare_seed2 | -0.174 | -0.163, -0.163, -0.149, -0.142, -0.105 | no | -0.069 | -2.05 | upaul.agis.tineamadoloquine.boetquarinal.iudiemarch.aine.sciummot.ures |
| b5_poly_bare_x0y0_block4 | -0.098 | -0.132, -0.111, -0.100, -0.098, -0.091 | no | -0.007 | -1.96 | etrem.ihas.darmihicumunepro.quodneinprim.agnamhicub.itro.supellud.enos |
| b5_poly_bare_x0y0_seed2 | -0.174 | -0.172, -0.153, -0.130, -0.091, -0.091 | no | -0.083 | -2.05 | upaul.agis.tineamadoloquine.boetquarinal.iudiemarch.aine.sciummot.ures |
| b5_poly_bare_x0y0_seed3 | -0.132 | -0.182, -0.174, -0.127, -0.105, -0.095 | no | -0.037 | -2.011 | ocaus.amcu.piasamaretegoint.eetprobriant.iorismaref.acas.uecommeh.ortu |
| crib_pairhom_0_bohemiae | no placement | no placement, -0.429, -0.330, -0.281, -0.262 | no | n/a | -9.0 |  |
| crib_pairhom_0_caesar | -0.225 | -0.198, -0.194, -0.191, -0.178, -0.162 | no | -0.063 | -3.317 | ./siet/caesariam/muse/oantul/edi/iaa/mi/qrmie/iuesinstam./lrtum. |
| crib_pairhom_0_calicem | -0.279 | no placement, -0.281, -0.251, -0.251, -0.222 | no | n/a | -3.202 | ./ssli/calicemai/enim/rauito/eus/mac/im/ueest/sntsiustra./oeidu. |
| crib_pairhom_0_calicis | -0.244 | no placement, -0.222, -0.220, -0.216, -0.215 | no | n/a | -3.022 | ./auco/eicalicis/teaq/sieome/ntu/cil/sc/titur/uerandatis./eione. |
| crib_pairhom_0_calix | -0.313 | -0.293, -0.259, -0.218, -0.216, -0.213 | no | -0.1 | -2.982 | ./aaes/mieruntid/tere/eiisre/cpa/tiu/dt/untam/aemamcalix./enspe. |
| crib_pairhom_0_cesar | -0.234 | -0.223, -0.220, -0.218, -0.194, -0.180 | no | -0.054 | -2.808 | ./sies/riendatiu/mlna/misspe/uei/tid/ut/oamiu/iluscesare./easun. |
| crib_pairhom_0_concilium | no placement | no placement, no placement, -0.240, -0.220, -0.200 | no | n/a | -9.0 |  |
| crib_pairhom_0_filius | -0.255 | -0.270, -0.213, -0.205, -0.185, -0.182 | no | -0.073 | -3.172 | ./iefu/asfiliust/ceid/osiuen/mae/usl/tu/cicet/eetiariper./niume. |
| crib_pairhom_0_imperator | no placement | no placement, no placement, -0.302, -0.185, -0.160 | no | n/a | -9.0 |  |
| crib_pairhom_0_lutherani | no placement | no placement, no placement, -0.393, -0.346, -0.329 | no | n/a | -9.0 |  |
| crib_pairhom_0_non | -0.198 | -0.191, -0.188, -0.187, -0.173, -0.163 | no | -0.035 | -2.966 | ./ntia/leindemeu/sent/uepart/uct/med/um/iesti/teinnonmih./teama. |
| crib_pairhom_0_pater | -0.237 | -0.236, -0.228, -0.209, -0.193, -0.166 | no | -0.071 | -2.868 | ./eist/eusimacui/eoin/ouatop/eoi/cum/ic/daein/ionessequa./pater. |
| crib_pairhom_0_permissio | no placement | no placement, no placement, -0.301, -0.270, -0.193 | no | n/a | -9.0 |  |
| crib_pairhom_0_pontifex | no placement | no placement, -0.419, -0.269, -0.251, -0.235 | no | n/a | -9.0 |  |
| crib_pairhom_0_quod | -0.191 | -0.194, -0.185, -0.181, -0.137, -0.123 | no | -0.068 | -2.936 | ./ueci/aicitauir/mrid/uilige/spe/uit/ru/mamen/ernunquoda./eaiti. |
| crib_pairhom_0_regem | -0.280 | -0.236, -0.226, -0.221, -0.214, -0.165 | no | -0.114 | -3.125 | ./giri/marcoetas/ntca/ialiqu/dei/tao/st/uenie/itegregemp./ueian. |
| crib_pairhom_0_rex | -0.227 | -0.255, -0.235, -0.207, -0.207, -0.192 | no | -0.035 | -2.562 | ./eeri/eiranouit/uiad/misicl/uae/uin/tu/mouer/eirexcensi./loiam. |
| crib_pairhom_0_sanctitas | -0.224 | no placement, no placement, -0.260, -0.233, -0.223 | no | n/a | -2.571 | ./sine/sanctitas/lect/uareuo/edi/tat/st/uilia/ieasubscum./oieum. |
| crib_pairhom_0_utraque | -0.288 | no placement, -0.235, -0.214, -0.204, -0.196 | no | n/a | -3.362 | ./snri/utraqueti/mual/otriam/edn/etq/ie/iumne/nuesarsfac./muiru. |
| crib_pairhom_6_bohemiae | -0.343 | -0.370, -0.362, -0.292, -0.275, -0.272 | no | -0.071 | -3.037 | oci./bohemiaei./aeui./deinis/ep/rei./m./esac/ceosumuult/nratc |
| crib_pairhom_6_caesar | -0.204 | -0.225, -0.201, -0.187, -0.186, -0.162 | no | -0.042 | -2.745 | ius./cioetprae./rstr./caesar/su/nae./n./eoru/usimmitter/eerau |
| crib_pairhom_6_calicem | -0.317 | -0.293, -0.260, -0.255, -0.244, -0.226 | no | -0.091 | -3.492 | ter./ntcalicem./csii./uemaxi/ou/aem./u./aice/estdesiita/sqcae |
| crib_pairhom_6_calicis | -0.275 | -0.266, -0.238, -0.238, -0.227, -0.218 | no | -0.057 | -2.769 | aei./calicissa./saut./dsatis/ep/esa./m./inse/eaautruult/nosce |
| crib_pairhom_6_calix | -0.312 | -0.318, -0.281, -0.260, -0.257, -0.246 | no | -0.065 | -3.751 | ctu./icalixime./iord./smeinq/in/ume./u./lsit/tocusarrom/uaint |
| crib_pairhom_6_cesar | -0.189 | -0.246, -0.231, -0.220, -0.211, -0.182 | no | -0.007 | -3.122 | iuo./eiecesari./atse./nricam/pe/eri./a./coau/utindissin/mnatu |
| crib_pairhom_6_concilium | -0.336 | -0.278, -0.240, -0.238, -0.230, -0.215 | no | -0.121 | -2.87 | ocu./concilium./iest./tumpri/an/tum./i./csic/ceossesser/ocirc |
| crib_pairhom_6_filius | -0.260 | -0.293, -0.216, -0.208, -0.202, -0.173 | no | -0.087 | -3.14 | net./enfiliusi./urar./tsitcu/me/msi./e./iuue/ernullaadm/oouie |
| crib_pairhom_6_imperator | -0.317 | -0.242, -0.232, -0.219, -0.206, -0.194 | no | -0.124 | -2.497 | moi./imperator./tecu./torius/un/tor./m./esto/oemineccla/gitco |
| crib_pairhom_6_lutherani | -0.416 | -0.387, -0.376, -0.350, -0.350, -0.340 | no | -0.076 | -3.005 | uso./lutherani./acui./gnitur/ep/tni./m./hsas/scumaduult/obars |
| crib_pairhom_6_non | -0.207 | -0.226, -0.210, -0.198, -0.193, -0.186 | no | -0.021 | -3.101 | eim./seuenonsu./ntod./usueli/ra/isu./i./eeni/itericoomn/aanti |
| crib_pairhom_6_pater | -0.266 | -0.233, -0.230, -0.227, -0.204, -0.203 | no | -0.063 | -3.159 | sre./esuolutut./tinc./iutemp/di/mut./u./ostr/riserannia/pater |
| crib_pairhom_6_permissio | -0.223 | -0.302, -0.291, -0.275, -0.234, -0.216 | no | -0.007 | -2.889 | etu./cebassime./ipsi./smenda/mr/ume./o./aiit/tpermissio/uaint |
| crib_pairhom_6_pontifex | -0.401 | -0.308, -0.284, -0.279, -0.270, -0.267 | no | -0.133 | -3.674 | oou./pontifexs./ease./dxserm/en/uxs./i./tqeo/oaomnissal/treco |
| crib_pairhom_6_quod | -0.237 | -0.214, -0.196, -0.176, -0.174, -0.159 | no | -0.078 | -2.882 | eil./eequodtui./tpsi./tuidha/es/mui./b./unti/ipercassim/uotii |
| crib_pairhom_6_regem | -0.263 | -0.264, -0.240, -0.236, -0.214, -0.206 | no | -0.056 | -3.34 | rtm./iregemins./isli./cnsati/iu/ons./u./grit/tsredillae/uuiat |
| crib_pairhom_6_rex | -0.193 | -0.253, -0.240, -0.240, -0.220, -0.219 | yes | 0.026 | -2.609 | iuo./eirexstii./tame./siisco/la/eii./r./eitu/uaindemmen/untqu |
| crib_pairhom_6_rex_seed2 | -0.262 | -0.261, -0.242, -0.238, -0.233, -0.230 | no | -0.031 | -3.877 | cai./lctoretur./tism./qurrex/eu/pur./n./oita/aicusessem/dstra |
| crib_pairhom_6_sanctitas | -0.312 | -0.286, -0.247, -0.243, -0.236, -0.188 | no | -0.124 | -2.96 | aoi./sanctitas./teme./dasein/up/las./i./cito/oeamnummer/tutno |
| crib_pairhom_6_utraque | -0.253 | -0.250, -0.243, -0.209, -0.206, -0.206 | no | -0.047 | -3.062 | uil./iutraqued./usno./sedisc/bo/med./t./reui/isuetannon/ptumi |
| crib_poly_none_bohemiae | -0.309 | -0.359, -0.297, -0.289, -0.258, -0.249 | no | -0.061 | -2.203 | miame.anim.ocabanautetumcre.ppelumquiarb.isdignautf.acae.stimxxpo.sueh |
| crib_poly_none_caesar | -0.220 | -0.264, -0.257, -0.228, -0.215, -0.167 | no | -0.054 | -2.068 | eateu.olae.natuolodiuideatu.mmundetsatqu.aesaclodix.taqu.embellin.esce |
| crib_poly_none_calicem | -0.252 | -0.337, -0.307, -0.297, -0.285, -0.254 | yes | 0.001 | -2.136 | eoani.apon.doliapartiumnobi.tuidmeamobli.cerosparth.acas.quoeffud.emin |
| crib_poly_none_calicis | -0.581 | no placement, -0.504, -0.486, -0.389, -0.320 | no | n/a | -2.503 | touti.nfor.moninpublileroni.ssimequeduca.dtedipuelh.uoca.tloqfpsm.reit |
| crib_poly_none_calix | -0.163 | -0.269, -0.256, -0.253, -0.239, -0.206 | yes | 0.043 | -2.056 | ealex.itse.dsinihicunumesin.quodprimagin.armanticub.isin.eusettud.emor |
| crib_poly_none_calix_seed2 | -0.218 | -0.327, -0.262, -0.258, -0.212, -0.190 | no | -0.028 | -2.113 | tietn.emca.liquemeronostieg.opulsaesiequ.idsiumerof.ecen.doiambol.arua |
| crib_poly_none_calix_seed3 | -0.231 | -0.271, -0.258, -0.255, -0.246, -0.240 | yes | 0.009 | -2.118 | esiqu.idoe.tsirificagamexpr.aautmeicopiu.sqcordical.isig.nasedfat.emre |
| crib_poly_none_cesar | -0.205 | -0.278, -0.250, -0.247, -0.226, -0.198 | no | -0.008 | -2.088 | natui.tman.daritprecicenati.ocidenteatri.auelimteof.rati.solummod.ubin |
| crib_poly_none_concilium | -0.263 | no placement, no placement, no placement, -0.414, -0.212 | no | n/a | -2.151 | amest.enda.ldebeneritquamet.iiofracumcet.marmonerip.emet.simannil.auta |
| crib_poly_none_filius | -0.248 | -0.285, -0.245, -0.244, -0.225, -0.155 | no | -0.093 | -2.135 | ieaqu.amhi.sexfamacolocienu.obustintexaf.richumacog.arau.ideimmos.itfi |
| crib_poly_none_haereticus | -0.357 | -0.383, -0.359, -0.274, -0.263, -0.256 | no | -0.101 | -2.24 | inhis.ubni.mcuroquaeretinus.gesmaioachos.ciansquaef.unus.decillex.itsi |
| crib_poly_none_imperator | -0.290 | -0.401, -0.351, -0.326, -0.298, -0.253 | no | -0.037 | -2.135 | etred.octe.mbrioconsispetri.ssimperatori.benticrasf.rugi.estecchl.ende |
| crib_poly_none_lutherani | -0.325 | -0.325, -0.312, -0.293, -0.267, -0.267 | no | -0.059 | -2.225 | niung.ulis.diuemputofranimf.oredasutiume.istieputoc.uime.nhisplob.sten |
| crib_poly_none_non | -0.193 | -0.283, -0.268, -0.259, -0.224, -0.214 | yes | 0.021 | -2.085 | umetn.ecau.saeneceronorumex.plisqueraefi.athancerog.emen.tpauccos.triu |
| crib_poly_none_pater | -0.211 | -0.246, -0.245, -0.240, -0.230, -0.212 | yes | 0.001 | -2.099 | ernei.usre.coniusutabaterui.llictentonui.retrisumag.noui.daressac.etid |
| crib_poly_none_permissio | -0.400 | no placement, -0.376, -0.346, -0.319, -0.286 | no | n/a | -2.263 | eamet.quae.famicumpsispermi.ssionemnammi.renatumhsx.caci.esaluuso.epid |
| crib_poly_none_pontifex | -0.209 | -0.287, -0.249, -0.245, -0.218, -0.190 | no | -0.019 | -2.072 | nment.egon.umeterepatasiceb.albusnesmeex.cipothesad.emet.iamigrau.isti |
| crib_poly_none_quod | -0.200 | -0.280, -0.233, -0.222, -0.188, -0.168 | no | -0.032 | -2.081 | egatu.amce.niquamasprostiqu.odunstasclar.iescumasph.aiqu.ediemmon.esue |
| crib_poly_none_regem | -0.245 | -0.277, -0.258, -0.247, -0.234, -0.209 | no | -0.036 | -2.147 | uasci.emau.daegemetointursi.onidtuetresi.autribetop.ereq.uorummod.uxil |
| crib_poly_none_rex | -0.212 | -0.234, -0.228, -0.217, -0.208, -0.204 | no | -0.008 | -2.1 | aetdi.usex.cepiusproboranti.mmigratreuti.nareisprof.unti.ameassoc.arid |
| crib_poly_none_utraque | -0.249 | -0.297, -0.290, -0.282, -0.281, -0.240 | no | -0.009 | -2.144 | epist.ilos.mortihincaudeora.quamdeinorit.oegoalidub.ipra.ecpellum.ente |

## Meister vowel-headed column design: exhaustive coverage test (meister_enum.py)

48 configurations (view x null x orientation x 1 or 2 columns per group), 200 shuffles each.
Coverage = pair tokens falling on letter cells, best over every column choice, group order and start.

| view | null | orient | cols/group | pairs | real | ctrl median | ctrl max | p(ctrl>=real) |
|---|---|---|---|---|---|---|---|---|
| groups | 0 | tu | 2 | 65 | 51 | 43 | 50 | 0.0 |
| groups | 0 | ut | 1 | 65 | 42 | 33 | 40 | 0.0 |
| nom | 3 | ut | 2 | 50 | 41 | 37 | 42 | 0.005 |
| groups | 0 | ut | 2 | 65 | 51 | 44 | 51 | 0.005 |
| groups | 6 | tu | 2 | 57 | 50 | 42 | 52 | 0.01 |
| groups | 2 | tu | 2 | 62 | 51 | 44 | 51 | 0.01 |
| nom | 0 | ut | 1 | 51 | 32 | 27 | 32 | 0.015 |
| groups | 0 | tu | 1 | 65 | 39 | 33 | 41 | 0.02 |
| nom | 2 | tu | 2 | 49 | 40 | 36 | 41 | 0.025 |
| groups | 2 | ut | 2 | 62 | 49 | 44 | 51 | 0.025 |
| groups | None | tu | 1 | 71 | 39 | 34 | 42 | 0.03 |
| groups | 6 | ut | 1 | 57 | 36 | 31 | 38 | 0.03 |

## What the runs show (26 December 2026)

- Nothing reads as Latin or Italian sentences. The best-looking outputs are strings of word fragments
  (e.g. b1_flexcol_bare_n6 ".s.eali.ussumego.sedho.minec.olumfacta...", b3_poly_bare_zl "ositquidstuprimiciaemego...").
  Free searches of this size make such fragments from shuffled figures too.
- The degenerate optimum is gone: with the length-neutral score, the Latin frequency prior and the repeat penalty no
  run collapses into 'iiii'/'xxxx'.
- Several runs beat their 5 shuffled controls by small margins (0.015-0.058 per figure). None of them holds:
  - reseeding the same search loses the margin (flexcol nom null 6: +0.037 at seed 1560, -0.069 at seed 2;
    poly nom la-letters: +0.020, then -0.026 and -0.002; flexcol nom null 6 Italian +0.015, then -0.049;
    flexcol nom without singles +0.049, then -0.117; poly bare x0y0 -0.055, then -0.083 and -0.037, block control -0.007);
  - block-shuffled controls (blocks of 4 figures, keeping short repeats such as 2830 and 630) take away the bareT margin
    (+0.017/+0.020 against figure shuffles, -0.044 against block shuffles) and cut poly nom to +0.015-0.016;
  - where the margin survives a reseed (poly nom Italian: +0.052 and +0.058) the two outputs are different nonsense
    ("iaerzbis ltacauanoconsipr ..." and "rsonabge dranslatichteuac ..."). A key that is right gives the same text
    each time. The margin comes from the repeats in the real figures (628301 x2, 2830 x3, 630 x5): shuffling
    destroys them, and a fitted key scores the repeated stretch twice.
- Meister vowel-headed column design (exhaustive coverage, meister_enum.py): the lowest p-values (groups view,
  null 0) come from the repeated pairs alone: those configurations are just as extreme on the "best 21/42 cells of
  any kind" statistic (p 0.000-0.005), and relative to it the Meister cells add nothing (p_diff 0.04-0.9). The one
  Meister-specific p of 0.01 (groups, null 6, tu, 2 columns per group) is the best of 48 configurations, which is
  what chance gives. No evidence for the design.
- Cribs (poly: zeros skipped; pairhom: null 6 or 0, nom runs): no crib beats its controls reproducibly. 'rex' (pairhom null 6)
  beat them at seed 1560 (+0.026) and lost at seed 2 (-0.031); 'calix' (poly, bare string) beat them by +0.043 at seed 1560, then -0.028 and +0.009 at seeds 2 and 3, each
  time with a different nonsense text; 'pater' (poly) beat them by +0.001 with nonsense output ("ernei.usre.coniusutabaterui..."). 'maximilianus', 'communione' and (pairhom) several
  long cribs have no consistent placement at all.
- Verdict: no decipherment. The searches with controls give no signal for any of the systems tried; with
  119-157 figures and the tokenisation unknown, a negative result does not rule the systems out.
