# Manual lookup checklist

Generated 2026-08-22 by `manual_lookup.py`. Every item here is a field the pipeline could not settle from a fetched page. Re-run the generator after any of them is resolved and the item will disappear from the list only once the underlying data changes -- the checklist is derived, not stateful.

## 1. Timetable of Classes -- offering terms

The Timetable is login-gated and was deliberately not scraped, so **every** `terms_offered` cell in `courses` reads `UNVERIFIED` (7676 rows). Checking all of them is pointless; these are the ones a degree plan is most likely to turn on. Look each up at <https://selfservice.banner.vt.edu/ssb/HZSKVTSC.P_ProcRequest>.

### 1b. Choose 6 courses - 18 credit hours of ACIS Electives. All ACIS 3000-le (`ACCOUNTING-AND-INFORMATION-SYSTEMS-R023`, 10 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `ACCOUNTING-AND-INFORMATION-SYSTEMS-R023` in `requirements`.

  `ACIS 3116`, `ACIS 3314`, `ACIS 4024`, `ACIS 4114`, `ACIS 4124`, `ACIS 4364`, `ACIS 4414`, `ACIS 4454`, `ACIS 4664`, `ACIS 4684`

### 1c. Select one of the following: (`APPLIED-PUBLIC-POLICY-STUDIES-R008`, 21 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `APPLIED-PUBLIC-POLICY-STUDIES-R008` in `requirements`.

  `CS 4164`, `IS 4024`, `IS 4054`, `IS 4064`, `IS 4074`, `IS 4174`, `IS 4614`, `IS 4714`, `PHIL 3015`, `PPE 3016`, `PSCI 4214`, `PSCI 4314`, `PSCI 4324`, `PSCI 4414`, `PSCI 4514`, `PSCI 4724`, `PSCI 4754`, `PSCI 4974`, `PSCI 4974H`, `PSCI 4994`, `PSCI 4994H`

### 1d. Select two of the following: (`APPLIED-PUBLIC-POLICY-STUDIES-R009`, 24 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `APPLIED-PUBLIC-POLICY-STUDIES-R009` in `requirements`.

  `IS 3044`, `IS 3064`, `IS 3115`, `IS 3116`, `IS 3144`, `IS 3154`, `IS 3164`, `IS 3174`, `IS 3384`, `IS 3394`, `IS 3594`, `IS 3624`, `IS 3625`, `IS 3626`, `IS 3814`, `IS 4034`, `IS 4174`, `IS 4714`, `PSCI 3724`, `UAP 3344`, `UAP 3414`, `UAP 3444`, `UAP 3714`, `UAP 3744`

### 1e. Select at least two linked or inclusive laboratory courses of the foll (`BIOLOGICAL-SCIENCES-BS-BIOLOGY-EDUCATION-R027`, 22 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `BIOLOGICAL-SCIENCES-BS-BIOLOGY-EDUCATION-R027` in `requirements`.

  `BIOL 3014`, `BIOL 3024`, `BIOL 3104`, `BIOL 3204`, `BIOL 3254`, `BIOL 3264`, `BIOL 3454`, `BIOL 4004`, `BIOL 4164`, `BIOL 4304`, `BIOL 4314`, `BIOL 4354`, `BIOL 4404`, `BIOL 4454`, `BIOL 4484`, `BIOL 4624`, `BIOL 4644`, `BIOL 4674`, `BIOL 4704`, `BIOL 4714`, `BIOL 4724`, `BIOL 4824`

### 1f. c. Select at least 12 credits at the 3000 or 4000 level from the follo (`BIOLOGICAL-SCIENCES-BS-R054`, 84 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `BIOLOGICAL-SCIENCES-BS-R054` in `requirements`.

  `ALS 2304`, `ALS 3104`, `ALS 3204`, `BCHM 3114`, `BIOL 1024`, `BIOL 1034`, `BIOL 1054`, `BIOL 1064`, `BIOL 1074`, `BIOL 1135`, `BIOL 1136`, `BIOL 2214`, `BIOL 2304`, `BIOL 2404`, `BIOL 2504`, `BIOL 2604`, `BIOL 2614`, `BIOL 3014`, `BIOL 3024`, `BIOL 3104`, `BIOL 3134`, `BIOL 3204`, `BIOL 3254`, `BIOL 3264`, `BIOL 3404`, `BIOL 3454`, `BIOL 3514`, `BIOL 3774`, `BIOL 3954`, `BIOL 4004`, `BIOL 4014`, `BIOL 4104`, `BIOL 4114`, `BIOL 4134`, `BIOL 4164`, `BIOL 4304`, `BIOL 4314`, `BIOL 4334`, `BIOL 4354`, `BIOL 4404`, `BIOL 4454`, `BIOL 4474`, `BIOL 4484`, `BIOL 4554`, `BIOL 4564`, `BIOL 4574`, `BIOL 4594`, `BIOL 4624`, `BIOL 4634`, `BIOL 4644`, `BIOL 4664`, `BIOL 4674`, `BIOL 4684`, `BIOL 4704`, `BIOL 4714`, `BIOL 4724`, `BIOL 4734`, `BIOL 4814`, `BIOL 4824`, `BIOL 4844`, `BIOL 4854`, `BIOL 4864`, `BIOL 4874`, `BIOL 4884`, `BIOL 4974`, `BIOL 4994`, `CSES 3114`, `CSES 3124`, `FIW 2314`, `FIW 4334`, `FIW 4344`, `FIW 4424`, `FIW 4614`, `FIW 4624`, `FST 3604`, `FST 3614`, `FST 4634`, `NEUR 2025`, `NEUR 2026`, `PPWS 4104`, `PPWS 4114`, `PSYC 2064`, `PSYC 4064`, `PSYC 4264`

### 1g. Select two of the following: (`CLASSICAL-STUDIES-BA-R009`, 20 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `CLASSICAL-STUDIES-BA-R009` in `requirements`.

  `ART 3004`, `ART 3074`, `ART 3174`, `CLA 1134`, `CLA 2224`, `CLA 2234`, `CLA 2434`, `CLA 2464`, `CLA 3954`, `HIST 3274`, `HIST 3284`, `HIST 3294`, `HIST 3304`, `HIST 3314`, `PHIL 2115`, `PHIL 4014`, `RLCL 2424`, `RLCL 3414`, `RLCL 3424`, `RLCL 4324`

### 1h. Course menu: Major Restricted Electives. A list of eligible alternativ (`COMMUNICATION-BA-R049`, 22 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `COMMUNICATION-BA-R049` in `requirements`.

  `ADV 2134`, `ADV 4324`, `CMST 3024`, `CMST 3124`, `CMST 3134`, `CMST 4174`, `CMST 4214`, `CMST 4244`, `COMM 4204`, `ENGL 3844`, `ENGL 4804`, `ENGL 4814`, `JMC 1114`, `JMC 2074`, `JMC 3254`, `JMC 4014`, `JMC 4064`, `JMC 4264`, `JMC 4334`, `PR 2044`, `PR 3324`, `PR 4074`

### 1i. Select four of the following: (`COMPUTATIONAL-MODELING-DATA-ANALYTICS-BS-R012`, 33 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `COMPUTATIONAL-MODELING-DATA-ANALYTICS-BS-R012` in `requirements`.

  `CMDA 3274`, `CMDA 4274`, `CMDA 4604`, `CMDA 4634`, `CS 3114`, `CS 4104`, `CS 4134`, `CS 4604`, `CS 4824`, `ECE 4424`, `ECON 4314`, `FREC 3044`, `GEOS 4084`, `MATH 3134`, `MATH 4144`, `MATH 4175`, `MATH 4176`, `MATH 4425`, `MATH 4426`, `MATH 4445`, `MATH 4446`, `PHYS 4755`, `STAT 4004`, `STAT 4204`, `STAT 4214`, `STAT 4364`, `STAT 4444`, `STAT 4504`, `STAT 4514`, `STAT 4534`, `STAT 4664`, `STAT 4734`, `STAT 4744`

### 1j. Select four of the following: (`ECONOMICS-BA-POLICY-REGULATION-R009`, 23 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `ECONOMICS-BA-POLICY-REGULATION-R009` in `requirements`.

  `FREC 1044`, `FREC 4434`, `FREC 4464`, `GEOG 3244`, `HIST 3554`, `IS 2114`, `IS 3154`, `IS 3164`, `IS 3174`, `NR 4014`, `PSCI 2014`, `PSCI 2064`, `PSCI 2074`, `PSCI 3554`, `PSCI 3714`, `PSCI 3724`, `PSCI 3744`, `PSCI 3854`, `SPIA 2554`, `UAP 3224`, `UAP 3354`, `UAP 3744`, `UAP 4644`

### 1k. Select five of the following (`ECONOMICS-BA-R007`, 32 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `ECONOMICS-BA-R007` in `requirements`.

  `ECON 3004`, `ECON 3024`, `ECON 3034`, `ECON 3054`, `ECON 3134`, `ECON 3144`, `ECON 3154`, `ECON 3174`, `ECON 3214`, `ECON 3314`, `ECON 3884`, `ECON 3914`, `ECON 4014`, `ECON 4044`, `ECON 4054`, `ECON 4074`, `ECON 4084`, `ECON 4124`, `ECON 4135`, `ECON 4136`, `ECON 4144`, `ECON 4214`, `ECON 4304`, `ECON 4314`, `ECON 4424`, `ECON 4434`, `ECON 4454`, `ECON 4514`, `ECON 4614`, `ECON 4864`, `ECON 4994`, `UAP 4714`

### 1l. Select one of the following: (`ENGLISH-BA-LITERATURE-R012`, 26 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `ENGLISH-BA-LITERATURE-R012` in `requirements`.

  `AFST 2644`, `CINE 3544`, `ENGL 2664`, `ENGL 3154`, `ENGL 3204`, `ENGL 3214`, `ENGL 3364`, `ENGL 3514`, `ENGL 3524`, `ENGL 3534`, `ENGL 3624`, `ENGL 3644`, `ENGL 3654`, `ENGL 3684`, `ENGL 3684H`, `ENGL 4054`, `ENGL 4114`, `ENGL 4124`, `ENGL 4164`, `ENGL 4214`, `ENGL 4504`, `ENGL 4514`, `ENGL 4664`, `ENGL 4684`, `ENGL 4784`, `NDIG 2804`

### 1m. Select two of the following: (`ENGLISH-BA-LITERATURE-R013`, 22 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `ENGLISH-BA-LITERATURE-R013` in `requirements`.

  `ENGL 3154`, `ENGL 3204`, `ENGL 3214`, `ENGL 3364`, `ENGL 3514`, `ENGL 3524`, `ENGL 3534`, `ENGL 3544`, `ENGL 3624`, `ENGL 3644`, `ENGL 3654`, `ENGL 3684`, `ENGL 4054`, `ENGL 4114`, `ENGL 4124`, `ENGL 4164`, `ENGL 4214`, `ENGL 4504`, `ENGL 4514`, `ENGL 4664`, `ENGL 4684`, `ENGL 4784`

### 1n. Select two of the following: (`ENGLISH-BA-PRE-EDUCATION-R014`, 23 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `ENGLISH-BA-PRE-EDUCATION-R014` in `requirements`.

  `ENGL 2434`, `ENGL 3024`, `ENGL 3154`, `ENGL 3204`, `ENGL 3214`, `ENGL 3424`, `ENGL 3434`, `ENGL 3524`, `ENGL 3534`, `ENGL 3544`, `ENGL 3624`, `ENGL 3684`, `ENGL 3684H`, `ENGL 4054`, `ENGL 4114`, `ENGL 4214`, `ENGL 4314H`, `ENGL 4504`, `ENGL 4514`, `ENGL 4664`, `ENGL 4684`, `ENGL 4784`, `ENGL 4854`

### 1o. Select two of the following: (`ENGLISH-BA-PRE-LAW-R014`, 21 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `ENGLISH-BA-PRE-LAW-R014` in `requirements`.

  `ENGL 3154`, `ENGL 3204`, `ENGL 3214`, `ENGL 3364`, `ENGL 3514`, `ENGL 3524`, `ENGL 3534`, `ENGL 3544`, `ENGL 3624`, `ENGL 3644`, `ENGL 3684`, `ENGL 4054`, `ENGL 4114`, `ENGL 4124`, `ENGL 4164`, `ENGL 4214`, `ENGL 4504`, `ENGL 4514`, `ENGL 4664`, `ENGL 4684`, `ENGL 4784`

### 1p. Course menu: International Studies > No more than 9 credits from the f (`ENVIRONMENT-DEVELOPMENT-AND-GLOBAL-ECONOMY-MAJOR-R058`, 41 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `ENVIRONMENT-DEVELOPMENT-AND-GLOBAL-ECONOMY-MAJOR-R058` in `requirements`.

  `IS 3004`, `IS 3044`, `IS 3114`, `IS 3115`, `IS 3116`, `IS 3134`, `IS 3144`, `IS 3154`, `IS 3164`, `IS 3174`, `IS 3175`, `IS 3176`, `IS 3184`, `IS 3344`, `IS 3374`, `IS 3384`, `IS 3394`, `IS 3514`, `IS 3524`, `IS 3534`, `IS 3554`, `IS 3574`, `IS 3584`, `IS 3594`, `IS 3615`, `IS 3616`, `IS 3634`, `IS 3804`, `IS 3814`, `IS 3854`, `IS 4014`, `IS 4034`, `IS 4044`, `IS 4054`, `IS 4064`, `IS 4174`, `IS 4734`, `IS 4754`, `IS 4964`, `IS 4974`, `IS 4994`

### 1q. Select two of the following specific courses or courses from HD 1XXX,  (`HUMAN-DEVELOPMENT-BS-R013`, 25 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `HUMAN-DEVELOPMENT-BS-R013` in `requirements`.

  `CONS 2304`, `EDCI 2574`, `EDCO 2004`, `EDEP 2374`, `HD 3144`, `HD 4334`, `HD 4994`, `HIST 3164`, `PHS 2004`, `PHS 3534`, `PHS 3634`, `PHS 3654`, `PHS 4014`, `PHS 4044`, `PHS 4094`, `PSYC 2054`, `PSYC 2084`, `PSYC 2124`, `PSYC 3014`, `PSYC 3024`, `PSYC 3034`, `PSYC 3054`, `RLCL 3204`, `STS 3284`, `UAP 3464`

### 1r. Course menu: Political Science (PSCI). A list of eligible alternatives (`INTERNATIONAL-RELATIONS-BA-R041`, 23 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `INTERNATIONAL-RELATIONS-BA-R041` in `requirements`.

  `PSCI 1014`, `PSCI 2014`, `PSCI 2024`, `PSCI 3015`, `PSCI 3016`, `PSCI 3255`, `PSCI 3256`, `PSCI 3344`, `PSCI 3514`, `PSCI 3515`, `PSCI 3516`, `PSCI 3524`, `PSCI 3534`, `PSCI 3544`, `PSCI 3564`, `PSCI 3574`, `PSCI 3584`, `PSCI 3684`, `PSCI 3764`, `PSCI 3774`, `PSCI 3784`, `PSCI 4514`, `PSCI 4724`

### 1s. Course menu: International Studies (IS). A list of eligible alternativ (`INTERNATIONAL-RELATIONS-BA-R042`, 23 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `INTERNATIONAL-RELATIONS-BA-R042` in `requirements`.

  `IS 1024`, `IS 2114`, `IS 3104`, `IS 3175`, `IS 3176`, `IS 3184`, `IS 3554`, `IS 3594`, `IS 3624`, `IS 3814`, `IS 3924`, `IS 4054`, `IS 4064`, `IS 4104`, `IS 4114`, `IS 4124`, `IS 4144`, `IS 4154`, `IS 4184`, `IS 4614`, `IS 4734`, `IS 4736`, `IS 4964`

### 1t. Course menu: International Studies (IS). A list of eligible alternativ (`INTERNATIONAL-RELATIONS-BA-R043`, 33 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `INTERNATIONAL-RELATIONS-BA-R043` in `requirements`.

  `IS 2034`, `IS 2044`, `IS 2104`, `IS 2474`, `IS 3004`, `IS 3114`, `IS 3134`, `IS 3144`, `IS 3154`, `IS 3164`, `IS 3174`, `IS 3194`, `IS 3374`, `IS 3625`, `IS 3626`, `IS 3634`, `IS 3704`, `IS 3734`, `IS 3795`, `IS 3796`, `IS 3804`, `IS 3854`, `IS 3894`, `IS 3934`, `IS 3944`, `IS 3954`, `IS 4014`, `IS 4024`, `IS 4034`, `IS 4044`, `IS 4754`, `IS 4974`, `IS 4994`

### 1u. Course menu: Topic area 1: Global Ethics and Human Rights. A list of e (`INTERNATIONAL-STUDIES-BA-R027`, 83 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `INTERNATIONAL-STUDIES-BA-R027` in `requirements`.

  `AAEC 1005`, `AAEC 1006`, `AFST 2204`, `AFST 2454`, `ECON 3024`, `GEOG 1004`, `GEOG 2034`, `GEOG 4074`, `HIST 3254`, `HIST 3364`, `HIST 3494`, `HIST 3554`, `HIST 3624`, `HUM 1324`, `HUM 2104`, `IS 2084`, `IS 2134`, `IS 2474`, `IS 2484`, `IS 3064`, `IS 3144`, `IS 3184`, `IS 3384`, `IS 3394`, `IS 3634`, `IS 4004`, `IS 4014`, `IS 4034`, `IS 4054`, `IS 4064`, `IS 4614`, `IS 4734`, `IS 4754`, `PSCI 2014`, `PSCI 3255`, `PSCI 3256`, `PSCI 3384`, `PSCI 3394`, `PSCI 3684`, `PSCI 3694`, `PSCI 3724`, `PSCI 3744`, `PSCI 3754`, `PSCI 3764`, `PSCI 3774`, `PSCI 4414`, `PSCI 4614`, `PSCI 4624`, `PSCI 4644`, `PSCI 4714`, `PSCI 4724`, `PSCI 4734`, `PSVP 2044`, `PSVP 4104`, `RLCL 1004`, `RLCL 1034`, `RLCL 1044`, `RLCL 2204`, `RLCL 2474`, `RLCL 3014`, `RLCL 3494`, `RLCL 4024`, `SOC 1004`, `SOC 1014`, `SOC 2004`, `SOC 2034`, `SOC 2454`, `SOC 3004`, `SOC 3014`, `SOC 3314`, `SOC 4124`, `SOC 4764`, `UAP 4264`, `UAP 4764`, `WGS 1824`, `WGS 2114`, `WGS 2204`, `WGS 2254`, `WGS 2264`, `WGS 2284`, `WGS 3004`, `WGS 3014`, `WGS 3214`

### 1v. Course menu: Topic area 2: Intercultural Communication and Global Medi (`INTERNATIONAL-STUDIES-BA-R028`, 45 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `INTERNATIONAL-STUDIES-BA-R028` in `requirements`.

  `ARBC 3274`, `ARBC 3304`, `ARBC 3474`, `ARBC 4334`, `CHN 2734`, `CHN 3304`, `CHN 3474`, `CHN 3514`, `CHN 3524`, `CHN 3534`, `COMM 2084`, `FR 2714`, `FR 3154`, `FR 3164`, `FR 3454`, `GER 2724`, `GER 3204`, `GER 3474`, `HIST 2124`, `HUM 3204`, `IS 3594`, `IS 3624`, `ITAL 3305`, `ITAL 3306`, `ITAL 3474`, `JMC 4044`, `JUD 2134`, `PSCI 3244`, `RLCL 1024`, `RLCL 1904`, `RLCL 2004`, `RLCL 2324`, `RLCL 3204`, `RLCL 3224`, `RUS 2734`, `RUS 3304`, `RUS 3314`, `RUS 4204`, `RUS 4304`, `SOC 2054`, `SPAN 2764`, `SPAN 3304`, `SPAN 3464`, `SPAN 3474`, `SPAN 3484`

### 1w. Course menu: Topic area 3: Global Entrepreneurship and Innovation. A l (`INTERNATIONAL-STUDIES-BA-R029`, 24 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `INTERNATIONAL-STUDIES-BA-R029` in `requirements`.

  `AAEC 3024`, `AAEC 3204`, `AAEC 4135`, `AAEC 4136`, `ECON 2005`, `ECON 2006`, `ECON 3214`, `ECON 4124`, `ECON 4135`, `ECON 4136`, `GEOG 2134`, `GEOG 4054`, `GEOG 4204`, `GEOG 4764`, `IS 2064`, `IS 3164`, `IS 3166`, `IS 3175`, `IS 3176`, `IS 3554`, `IS 3804`, `IS 3814`, `MGT 2504`, `MGT 3094`

### 1x. Course menu: Topic area 4: Urbanism and Sustainable Growth. A list of  (`INTERNATIONAL-STUDIES-BA-R030`, 26 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `INTERNATIONAL-STUDIES-BA-R030` in `requirements`.

  `AAEC 3324`, `AAEC 4204`, `AAEC 4324`, `AAEC 4464`, `ECON 3004`, `GEOG 1115`, `GEOG 1116`, `GEOG 2004`, `GEOG 3104`, `HIST 2494`, `IS 2044`, `IS 3154`, `SOC 3504`, `SPIA 2244`, `SPIA 2314`, `SPIA 2554`, `SPIA 3704`, `SPIA 4454`, `SPIA 4464`, `UAP 2114`, `UAP 3014`, `UAP 3024`, `UAP 3224`, `UAP 3344`, `UAP 3354`, `UAP 3744`

### 1y. Course menu: Topic area 5: Historical, Cultural, and Regional Studies. (`INTERNATIONAL-STUDIES-BA-R031`, 73 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `INTERNATIONAL-STUDIES-BA-R031` in `requirements`.

  `AFST 1814`, `ARBC 2774`, `ECON 4144`, `FR 3304`, `FR 3314`, `FR 4314`, `FR 4324`, `GEOG 1014`, `GEOG 3254`, `GEOG 3274`, `GER 3305`, `GER 3306`, `GER 4324`, `GER 4334`, `HIST 1025`, `HIST 1026`, `HIST 1215`, `HIST 1216`, `HIST 1234`, `HIST 1354`, `HIST 1516`, `HIST 2166`, `HIST 2184`, `HIST 2345`, `HIST 2346`, `HIST 2355`, `HIST 2356`, `HIST 2364`, `HIST 2484`, `HIST 2614`, `HIST 3364`, `HIST 3374`, `HIST 3484`, `HIST 3494`, `HIST 3504`, `HIST 3534`, `HIST 3544`, `HIST 3594`, `HIST 3614`, `HIST 3624`, `HIST 3644`, `HIST 3654`, `HIST 3664`, `HIST 3674`, `HIST 3804`, `HIST 4004`, `IS 1024`, `IS 2034`, `IS 2104`, `IS 3004`, `IS 3115`, `IS 3116`, `IS 3514`, `IS 3515`, `IS 3516`, `IS 3524`, `IS 3534`, `IS 3574`, `IS 3584`, `IS 3615`, `IS 3616`, `JUD 3544`, `PSCI 1014`, `RLCL 1214`, `RLCL 3504`, `RLCL 3544`, `SPAN 2744`, `SPAN 2754`, `SPAN 3404`, `SPAN 3414`, `SPAN 3444`, `SPAN 4205`, `SPAN 4206`

### 1z. Select two of the following: (`MINOR-ADAPTIVE-BRAIN-BEHAVIOR-R003`, 29 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-ADAPTIVE-BRAIN-BEHAVIOR-R003` in `requirements`.

  `ADV 2134`, `BDS 3134`, `BMES 3004`, `EDCO 2004`, `EDEP 2444`, `HD 1004`, `HD 2004`, `HD 3114`, `HIST 3714`, `HIST 3724`, `HNFE 2664`, `NEUR 2025`, `NEUR 2026`, `NEUR 2464`, `NEUR 3944`, `PSYC 1004`, `PSYC 2034`, `PSYC 2044`, `PSYC 2064`, `PSYC 3014`, `PSYC 3024`, `PSYC 3054`, `PSYC 4064`, `PSYC 4074`, `PSYC 4114`, `PSYC 4454`, `SOC 3714`, `SOC 4714`, `STS 2154`

### 1{. Select at least eleven credits from the following courses: (`MINOR-ANIMAL-POULTRY-SCIENCES-R003`, 26 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-ANIMAL-POULTRY-SCIENCES-R003` in `requirements`.

  `ALS 2504`, `ALS 3104`, `ALS 3204`, `ALS 3304`, `APSC 1464`, `APSC 2104`, `APSC 2114`, `APSC 2574`, `APSC 2714`, `APSC 3064`, `APSC 3254`, `APSC 3334`, `APSC 3434`, `APSC 3504`, `APSC 3754`, `APSC 3764`, `APSC 4174`, `APSC 4264`, `APSC 4304`, `APSC 4344`, `APSC 4404`, `APSC 4414`, `APSC 4444`, `APSC 4514`, `DASC 3134`, `FST 3214`

### 1|. Select two of the following: (`MINOR-ART-HISTORY-R004`, 22 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-ART-HISTORY-R004` in `requirements`.

  `ART 3004`, `ART 3024`, `ART 3034`, `ART 3044`, `ART 3054`, `ART 3064`, `ART 3074`, `ART 3084`, `ART 3104`, `ART 3174`, `ART 3184`, `ART 3284`, `ART 3384`, `ART 3484`, `ART 3584`, `ART 3674`, `ART 3684`, `ART 3774`, `ART 3784`, `ART 3864`, `ART 3874`, `ART 3884`

### 1}. Select two of the following: (`MINOR-BIOLOGICAL-SCIENCES-R011`, 25 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-BIOLOGICAL-SCIENCES-R011` in `requirements`.

  `ALS 4554`, `BIOL 3134`, `BIOL 3204`, `BIOL 3404`, `BIOL 3454`, `BIOL 3514`, `BIOL 3774`, `BIOL 3954`, `BIOL 4004`, `BIOL 4104`, `BIOL 4114`, `BIOL 4134`, `BIOL 4304`, `BIOL 4314`, `BIOL 4334`, `BIOL 4454`, `BIOL 4474`, `BIOL 4594`, `BIOL 4664`, `BIOL 4734`, `BIOL 4844`, `BIOL 4854`, `BIOL 4864`, `BIOL 4874`, `BIOL 4884`

### 1~. Course menu: Undergraduate Level Courses. A list of eligible alternati (`MINOR-BIOMEDICAL-ENGINEERING-R004`, 46 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-BIOMEDICAL-ENGINEERING-R004` in `requirements`.

  `BMES 3004`, `BMES 3124`, `BMES 3134`, `BMES 3144`, `BMES 3154`, `BMES 3164`, `BMES 3224`, `BMES 3704`, `BMES 4034`, `BMES 4084`, `BMES 4134`, `BMES 4154`, `BMES 4214`, `BMES 4614`, `BMES 4994`, `BSE 3534`, `BSE 4014`, `BSE 4564`, `BSE 4634`, `BSE 5634G`, `CHE 4104`, `CHE 4304`, `CHE 4544`, `CS 3724`, `CS 3824`, `CS 4784`, `CS 4884`, `ECE 4120`, `ECE 4580`, `ECE 4624`, `ESM 4105`, `ESM 4106`, `ESM 4204`, `ESM 4224`, `ESM 4234`, `ESM 4245`, `ESM 4246`, `ESM 4304`, `ISE 4624`, `ME 4134`, `ME 4344`, `ME 4824`, `ME 4864`, `MSE 4574`, `MSE 4614`, `NEUR 3844`

### 1. Course menu: Graduate Level Courses. A list of eligible alternatives f (`MINOR-BIOMEDICAL-ENGINEERING-R005`, 39 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-BIOMEDICAL-ENGINEERING-R005` in `requirements`.

  `BMES 5024`, `BMES 5054`, `BMES 5064`, `BMES 5074`, `BMES 5124`, `BMES 5154G`, `BMES 5164`, `BMES 5184`, `BMES 5204`, `BMES 5214`, `BMES 5234`, `BMES 5304`, `BMES 5314`, `BMES 5434`, `BMES 5514`, `BMES 5525`, `BMES 5534`, `BMES 5554`, `BMES 5574`, `BMES 5604`, `BMES 5614`, `BMES 5714`, `BMES 5724`, `BMES 5764`, `BMVS 5224`, `BSE 5544G`, `CHE 5044`, `CHE 5214`, `ECE 5605`, `ECE 5606`, `ESM 5224`, `ESM 5305`, `ISE 5154`, `ISE 5614`, `ISE 5644`, `ME 5134`, `ME 5174`, `ME 5714`, `ME 5864G`

### 1. Select 6 courses of the following: (`MINOR-CLASSICAL-STUDIES-R001`, 33 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-CLASSICAL-STUDIES-R001` in `requirements`.

  `ART 3074`, `ART 3084`, `ART 3174`, `ART 3184`, `CLA 2224`, `CLA 2234`, `CLA 2434`, `CLA 2454`, `CLA 2464`, `CLA 3954`, `GR 1105`, `GR 1106`, `GR 2104`, `GR 2114`, `HIST 1024`, `HIST 3274`, `HIST 3284`, `HIST 3294`, `HIST 3304`, `HIST 3314`, `LAT 1105`, `LAT 1106`, `LAT 2104`, `LAT 2114`, `LAT 2124`, `LAT 2134`, `LAT 3004`, `PHIL 2115`, `RLCL 1134`, `RLCL 2424`, `RLCL 2444`, `RLCL 3414`, `RLCL 3424`

### 1. Select one of the following: (`MINOR-ECONOMICS-DIVERSITY-EQUITY-INCLUSION-R002`, 27 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-ECONOMICS-DIVERSITY-EQUITY-INCLUSION-R002` in `requirements`.

  `AINS 3174`, `APS 3124`, `ARBC 2774`, `CHN 2734`, `CRIM 2504`, `HD 1134`, `HIST 2275`, `HUM 1704`, `HUM 3204`, `JUD 2134`, `MGT 3444`, `NDIG 1104`, `PHIL 2314`, `PSCI 3255`, `RLCL 1024`, `RLCL 1904`, `RLCL 2124`, `RLCL 3224`, `SOC 2004`, `SOC 2024`, `SOC 2034`, `SOC 2514`, `SPAN 2764`, `STS 2034`, `STS 3284`, `WGS 1824`, `WGS 2284`

### 1. Select 3 credits from Senior Design Courses or Departmental Undergradu (`MINOR-ENGINEERING-SCIENCE-MECHANICS-R006`, 22 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-ENGINEERING-SCIENCE-MECHANICS-R006` in `requirements`.

  `AOE 4065`, `AOE 4066`, `AOE 4165`, `AOE 4166`, `AOE 4994`, `BMES 4015`, `BMES 4016`, `BMES 4994`, `CEE 4104`, `CEE 4274`, `CEE 4334`, `CEE 4544`, `CEE 4654`, `CEE 4664`, `CEE 4994`, `ESM 4994`, `ME 4015`, `ME 4016`, `ME 4994`, `MSE 4075`, `MSE 4076`, `MSE 4994`

### 1. Select two of the following: (`MINOR-ENTREPRENEURSHIP-NEW-VENTURE-GROWTH-R004`, 37 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-ENTREPRENEURSHIP-NEW-VENTURE-GROWTH-R004` in `requirements`.

  `AAEC 3454`, `BIT 3414`, `CS 4624`, `CS 4644`, `CS 4704`, `ENGL 4814`, `FIN 3054`, `FIN 3074`, `FIN 3104`, `FIN 4234`, `HTM 3244`, `HTM 3424`, `IDS 4044`, `ISE 4304`, `MGT 1064`, `MGT 2114`, `MGT 2504`, `MGT 3304`, `MGT 3754`, `MGT 4084`, `MGT 4094`, `MGT 4964`, `MKTG 3104`, `MKTG 4144`, `MKTG 4254`, `MKTG 4304`, `MKTG 4354`, `MKTG 4454`, `SBIO 2104`, `SBIO 2614`, `SBIO 3004`, `SBIO 3445`, `SBIO 3446`, `SBIO 3454`, `SBIO 3464`, `SBIO 3554`, `STAT 3654`

### 1. Select minimum: 9 credits of the following, 6 or more from courses beg (`MINOR-ENVIRONMENTAL-SCIENCE-R005`, 28 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-ENVIRONMENTAL-SCIENCE-R005` in `requirements`.

  `BIOL 2804`, `BIOL 4004`, `BIOL 4164`, `BIOL 4334`, `BSE 3324`, `BSE 3334`, `CEE 3104`, `CHEM 4514`, `CHEM 4734`, `CSES 3614`, `CSES 4134`, `CSES 4854`, `ENSC 3634`, `ENSC 3644`, `ENSC 4244`, `ENSC 4314`, `ENSC 4764`, `ENSC 4774`, `ENT 4354`, `FIW 4434`, `FIW 4534`, `FREC 4354`, `FREC 4374`, `FREC 4784`, `GEOS 3304`, `GEOS 4634`, `GEOS 4804`, `WATR 3754`

### 1. Course menu: Elective Courses > Select 6 hours from the below list:. A (`MINOR-GLOBAL-DEVELOPMENT-POLITICAL-ECONOMY-R015`, 41 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-GLOBAL-DEVELOPMENT-POLITICAL-ECONOMY-R015` in `requirements`.

  `AAEC 3204`, `AAEC 3324`, `AAEC 4314`, `AAEC 4484`, `ECON 3034`, `ECON 3204`, `ECON 3254`, `ECON 3314`, `ECON 4124`, `ECON 4136`, `ECON 4144`, `IS 3164`, `IS 3174`, `IS 3175`, `IS 3176`, `IS 3184`, `IS 3374`, `IS 3384`, `IS 3394`, `IS 3514`, `IS 3524`, `IS 3534`, `IS 3554`, `IS 3574`, `IS 3584`, `IS 4014`, `IS 4054`, `IS 4064`, `IS 4754`, `IS 4974H`, `IS 4994`, `MGT 2314`, `MGT 2504`, `MGT 3094`, `PSCI 3684`, `PSCI 3804`, `PSCI 3814`, `PSCI 3854`, `SOC 3854`, `WGS 2114`, `WGS 3214`

### 1. Select 6 hours of the following: (`MINOR-GREEN-ENGINEERING-R003`, 53 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-GREEN-ENGINEERING-R003` in `requirements`.

  `AOE 4064`, `AOE 4634`, `BC 3014`, `BC 4314`, `BC 4334`, `BSE 3324`, `BSE 3334`, `BSE 3534`, `BSE 4304`, `BSE 4394`, `BSE 4524`, `CEE 3104`, `CEE 4104`, `CEE 4114`, `CEE 4134`, `CEE 4144`, `CEE 4264`, `CEE 4304`, `CEE 4314`, `CEE 4334`, `CEE 4344`, `CEE 4384`, `CEE 4394`, `CEE 4554`, `CHE 3144`, `CHE 4014`, `CHE 4015`, `CHE 4016`, `CHE 4114`, `ECE 4324`, `ECE 4364`, `ENGR 4134`, `ESM 4194`, `ISE 3204`, `ISE 4304`, `ISE 4644`, `ISE 4654`, `ME 4034`, `ME 4164`, `ME 4204`, `ME 4554`, `ME 4724`, `MINE 2114`, `MINE 2544`, `MINE 3644`, `MINE 4624`, `MINE 4644`, `MSE 2044`, `MSE 4055`, `NSEG 3145`, `NSEG 3146`, `NSEG 3604`, `NSEG 4204`

### 1. Select 6 hours of the following: (`MINOR-GREEN-ENGINEERING-R004`, 78 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-GREEN-ENGINEERING-R004` in `requirements`.

  `AAEC 3314`, `AAEC 3324`, `AAEC 4314`, `ARCH 4055`, `ARCH 4056`, `BIOL 2604`, `BIOL 2804`, `BIOL 4004`, `BIOL 4014`, `BIOL 4114`, `BIOL 4164`, `BIOL 4314`, `BIOL 4334`, `BIOL 4354`, `CHEM 4514`, `CHEM 4624`, `CHEM 4734`, `CSES 4334`, `CSES 4854`, `DASC 3134`, `ECON 4014`, `ENGL 3534`, `ENSC 3134`, `ENSC 3604`, `ENSC 3634`, `ENSC 3644`, `ENSC 4314`, `ENSC 4764`, `ENSC 4774`, `ENT 2004`, `FIW 2114`, `FIW 2234`, `FIW 4484`, `FIW 4614`, `FREC 2004`, `FREC 2114`, `FREC 2124`, `FREC 2134`, `FREC 2784`, `FREC 3754`, `GEOG 3104`, `GEOG 4204`, `GEOS 2104`, `GEOS 3014`, `GEOS 3034`, `GEOS 4634`, `GEOS 4804`, `HIST 3144`, `LAR 2554`, `LAR 3154`, `LAR 4034`, `PHIL 2304`, `PPWS 4264`, `PSYC 3024`, `RED 4604`, `SBIO 2124`, `SBIO 2504`, `SBIO 2514`, `SBIO 3004`, `SBIO 3324`, `SBIO 3434`, `SBIO 3444`, `SBIO 3454`, `SBIO 3554`, `SBIO 4164`, `SBIO 4444`, `SOC 3404`, `SPIA 4454`, `SPIA 4554`, `STS 2454`, `STS 3334`, `UAP 3344`, `UAP 3354`, `UAP 4264`, `UAP 4374`, `UAP 4394`, `UAP 4854`, `WATR 3104`

### 1. Course menu: HIST Group I (Empires, Colonialism, and Globalization). A (`MINOR-HISTORY-R002`, 22 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-HISTORY-R002` in `requirements`.

  `HIST 2166`, `HIST 2346`, `HIST 2364`, `HIST 2484`, `HIST 3004`, `HIST 3014`, `HIST 3234`, `HIST 3274`, `HIST 3294`, `HIST 3314`, `HIST 3364`, `HIST 3374`, `HIST 3554`, `HIST 3594`, `HIST 3604`, `HIST 3614`, `NDIG 1234`, `NDIG 3174`, `PSCI 3684`, `RLCL 2384`, `RLCL 2394`, `STS 2724`

### 1. Course menu: HIST Group II (Ideas, Traditions, and Cultures). A list o (`MINOR-HISTORY-R003`, 29 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-HISTORY-R003` in `requirements`.

  `AFST 2275`, `AFST 2276`, `APS 3214`, `CLA 2224`, `CLA 2234`, `CLA 2244`, `CRIM 2504`, `CRIM 3124`, `HIST 2134`, `HIST 2264`, `HIST 2355`, `HIST 2356`, `HIST 2494`, `HIST 2514`, `HIST 2544`, `HIST 2554`, `HIST 3084`, `HIST 3105`, `HIST 3106`, `HIST 3134`, `HIST 3164`, `HIST 3224`, `HIST 3324`, `HIST 3334`, `HIST 3694`, `NDIG 3804`, `RLCL 2374`, `RLCL 3344`, `RLCL 3504`

### 1. Choose a minimum of 10 credits from the following list: (`MINOR-HORTICULTURE-R002`, 29 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-HORTICULTURE-R002` in `requirements`.

  `BIOL 2304`, `CSES 2224`, `CSES 4064`, `FREC 2254`, `FREC 3354`, `FST 3114`, `HORT 2134`, `HORT 2144`, `HORT 2164`, `HORT 2184`, `HORT 2834`, `HORT 3324`, `HORT 3325`, `HORT 3326`, `HORT 3664`, `HORT 4205`, `HORT 4206`, `HORT 4334`, `HORT 4344`, `HORT 4504`, `HORT 4545`, `HORT 4546`, `HORT 4614`, `HORT 4654`, `HORT 4764`, `HORT 4784`, `HORT 4794`, `SPES 2004`, `SPES 2244`

### 1. Select 9 credits minimum of the following; 6 of these credits must be  (`MINOR-INTEGRATIVE-HEALTH-WELLNESS-R004`, 24 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-INTEGRATIVE-HEALTH-WELLNESS-R004` in `requirements`.

  `ADV 4324`, `CMST 3124`, `EDCO 2004`, `FREC 2134`, `HD 2314`, `HIST 3624`, `HIST 3724`, `HNFE 2544`, `HNFE 4114`, `HNFE 4224`, `HNFE 4354`, `HORT 4794`, `PHIL 3324`, `PSYC 2054`, `PSYC 3024`, `PSYC 3054`, `RLCL 1024`, `RLCL 1904`, `RLCL 2464`, `RLCL 3204`, `SOC 4704`, `SOC 4714`, `STS 3314`, `XXXX 4964`

### 1. Select one of the following: (`MINOR-INTERNATIONAL-BUSINESS-R004`, 46 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-INTERNATIONAL-BUSINESS-R004` in `requirements`.

  `ARBC 3644`, `ECON 3034`, `ECON 3314`, `ECON 3914`, `ECON 4124`, `ECON 4144`, `FREC 2784`, `GEOG 1014`, `GEOG 3104`, `GEOG 3254`, `HIST 1215`, `HIST 1216`, `HIST 1234`, `HIST 1354`, `HIST 1516`, `HIST 2114`, `HIST 2124`, `HIST 2166`, `HIST 2184`, `HIST 2345`, `HIST 2346`, `HIST 2355`, `HIST 2364`, `HIST 2394`, `HIST 2484`, `HIST 2724`, `HIST 3484`, `HIST 3554`, `HIST 3594`, `HIST 3644`, `HIST 3654`, `HIST 3664`, `HIST 3804`, `HTM 2454`, `HTM 3484`, `IS 1004`, `IS 2054`, `IS 2064`, `IS 3615`, `MGT 2204`, `PSCI 3584`, `RLCL 3204`, `RLCL 3494`, `SOC 4764`, `UAP 3344`, `WGS 4214`

### 1. Course menu: International Studies (IS). A list of eligible alternativ (`MINOR-INTERNATIONAL-RELATIONS-R005`, 36 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-INTERNATIONAL-RELATIONS-R005` in `requirements`.

  `GEOG 2034`, `GEOG 2134`, `GEOG 2224`, `GEOG 3844`, `IS 2104`, `IS 2474`, `IS 3164`, `IS 3174`, `IS 3194`, `IS 3514`, `IS 3534`, `IS 3584`, `IS 3594`, `IS 3615`, `IS 3616`, `IS 4044`, `IS 4104`, `IS 4114`, `IS 4124`, `PSCI 2114`, `PSCI 3374`, `PSCI 3634`, `PSCI 3804`, `PSCI 3814`, `PSCI 3825`, `PSCI 3854`, `PSCI 3894`, `PSCI 3924`, `PSCI 3934`, `PSCI 4034`, `PSCI 4144`, `PSCI 4154`, `PSCI 4184`, `PSCI 4614`, `PSCI 4734`, `PSCI 4736`

### 1. Course menu: Political Science (PSCI). A list of eligible alternatives (`MINOR-INTERNATIONAL-RELATIONS-R006`, 21 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-INTERNATIONAL-RELATIONS-R006` in `requirements`.

  `NDIG 3684`, `PHIL 3015`, `PSCI 1024`, `PSCI 2014`, `PSCI 3016`, `PSCI 3255`, `PSCI 3256`, `PSCI 3514`, `PSCI 3515`, `PSCI 3516`, `PSCI 3524`, `PSCI 3534`, `PSCI 3564`, `PSCI 3574`, `PSCI 3584`, `PSCI 3764`, `PSCI 3784`, `PSCI 4514`, `PSCI 4724`, `RLCL 3544`, `UAP 3774`

### 1. Course menu: History (HIST). A list of eligible alternatives for anoth (`MINOR-INTERNATIONAL-STUDIES-R014`, 32 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-INTERNATIONAL-STUDIES-R014` in `requirements`.

  `HIST 1025`, `HIST 1026`, `HIST 1215`, `HIST 1216`, `HIST 1516`, `HIST 2124`, `HIST 2166`, `HIST 2184`, `HIST 2345`, `HIST 2346`, `HIST 2355`, `HIST 2356`, `HIST 2364`, `HIST 3254`, `HIST 3324`, `HIST 3334`, `HIST 3344`, `HIST 3364`, `HIST 3484`, `HIST 3534`, `HIST 3544`, `HIST 3554`, `HIST 3594`, `HIST 3614`, `HIST 3624`, `HIST 3644`, `HIST 3654`, `HIST 3664`, `HIST 3674`, `HIST 4004`, `RLCL 3494`, `RLCL 3504`

### 1. Course menu: Religion and Culture (RLCL). A list of eligible alternati (`MINOR-INTERNATIONAL-STUDIES-R022`, 20 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-INTERNATIONAL-STUDIES-R022` in `requirements`.

  `HIST 3494`, `HIST 3504`, `HUM 3204`, `IS 2474`, `JUD 2134`, `JUD 3544`, `RLCL 1004`, `RLCL 1024`, `RLCL 1034`, `RLCL 1044`, `RLCL 1214`, `RLCL 1904`, `RLCL 2004`, `RLCL 2324`, `RLCL 3224`, `RLCL 4324`, `SOC 2054`, `SOC 4024`, `WGS 2204`, `WGS 3014`

### 1. Select two of the following: (`MINOR-LANGUAGE-SCIENCES-R004`, 25 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-LANGUAGE-SCIENCES-R004` in `requirements`.

  `CHN 4974`, `CLA 4974`, `EDCI 2614`, `ENGL 1514`, `ENGL 1524`, `ENGL 2034`, `ENGL 4004`, `ENGL 4054`, `ENGL 4974`, `FL 4974`, `GER 4334`, `GER 4974`, `GR 4974`, `ITAL 4974`, `JPN 4974`, `LAT 4974`, `NDIG 3304`, `PORT 4974`, `PSYC 4134`, `RLCL 3204`, `SPAN 3494`, `SPAN 3544`, `SPAN 4205`, `SPAN 4206`, `SPAN 4974`

### 1. Select four of the following: (`MINOR-LITERATURE-R003`, 33 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-LITERATURE-R003` in `requirements`.

  `AFST 2644`, `ENGL 2434`, `ENGL 2534`, `ENGL 2544`, `ENGL 2604`, `ENGL 2664`, `ENGL 2804`, `ENGL 3154`, `ENGL 3204`, `ENGL 3214`, `ENGL 3324`, `ENGL 3364`, `ENGL 3514`, `ENGL 3524`, `ENGL 3534`, `ENGL 3544`, `ENGL 3624`, `ENGL 3644`, `ENGL 3654`, `ENGL 3684`, `ENGL 3684H`, `ENGL 4114`, `ENGL 4124`, `ENGL 4164`, `ENGL 4214`, `ENGL 4504`, `ENGL 4514`, `ENGL 4664`, `ENGL 4684`, `ENGL 4744`, `ENGL 4854`, `ENGL 4954`, `ENGL 4954B`

### 1. Select 9 credit hours of the following: (`MINOR-MEDICINE-SOCIETY-R004`, 34 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-MEDICINE-SOCIETY-R004` in `requirements`.

  `APS 3124`, `ENGL 3154`, `ENGL 3534`, `HD 1004`, `HD 2004`, `HD 2314`, `HD 3114`, `HD 4324`, `HIST 3714`, `HIST 3724`, `HIST 3734`, `HUM 3204`, `PHIL 1304`, `PHIL 3314`, `PHIL 4604`, `PHS 2004`, `PSYC 3054`, `RLCL 1044`, `SOC 3714`, `SOC 4414`, `SOC 4704`, `SOC 4714`, `STS 2034`, `STS 2154`, `STS 2724`, `STS 3104`, `STS 3284`, `STS 3705`, `STS 3706`, `STS 4304`, `STS 4334`, `STS 4704`, `STS 4754`, `STS 4994`

### 1. Course menu: International Studies (IS). A list of eligible alternativ (`MINOR-NATIONAL-SECURITY-FOREIGN-AFFAIRS-R005`, 46 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-NATIONAL-SECURITY-FOREIGN-AFFAIRS-R005` in `requirements`.

  `FST 2044`, `GEOG 2224`, `GEOG 3844`, `IS 2474`, `IS 4004`, `IS 4014`, `IS 4044`, `PSCI 2034`, `PSCI 2104`, `PSCI 2114`, `PSCI 3004`, `PSCI 3034`, `PSCI 3054`, `PSCI 3104`, `PSCI 3114`, `PSCI 3115`, `PSCI 3116`, `PSCI 3125`, `PSCI 3126`, `PSCI 3134`, `PSCI 3135`, `PSCI 3136`, `PSCI 3184`, `PSCI 3194`, `PSCI 3594`, `PSCI 3624`, `PSCI 3625`, `PSCI 3626`, `PSCI 3704`, `PSCI 3734`, `PSCI 3795`, `PSCI 3796`, `PSCI 3804`, `PSCI 3814`, `PSCI 3825`, `PSCI 3894`, `PSCI 3924`, `PSCI 3934`, `PSCI 4024`, `PSCI 4034`, `PSCI 4074`, `PSCI 4144`, `PSCI 4184`, `PSCI 4734`, `PSCI 4736`, `PSCI 4744`

### 1. Select a minimum of 9 additional credits of the following: (`MINOR-NAVAL-ENGINEERING-R004`, 38 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-NAVAL-ENGINEERING-R004` in `requirements`.

  `AOE 3124`, `AOE 3134`, `AOE 3154`, `AOE 3164`, `AOE 3224`, `AOE 3234`, `AOE 3264`, `AOE 4024`, `AOE 4234`, `AOE 4265`, `AOE 4266`, `CEE 3104`, `CHE 2164`, `CS 3114`, `CS 3214`, `CS 3304`, `CS 3724`, `ECE 3054`, `ECE 3304`, `ECE 3504`, `ECE 3574`, `ECE 4224`, `ESM 2204`, `ESM 3054`, `ESM 4044`, `ESM 4734`, `ISE 2014`, `ISE 2404`, `ISE 3414`, `ISE 3614`, `ISE 3624`, `ME 2134`, `ME 3304`, `ME 3414`, `ME 4124`, `MSE 3054`, `MSE 4034`, `XXX 4994`

### 1. Select nine credits of the following: (`MINOR-NAVAL-LEADERSHIP-R005`, 20 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-NAVAL-LEADERSHIP-R005` in `requirements`.

  `HIST 3254`, `HIST 3484`, `HIST 3534`, `HIST 3544`, `HIST 3644`, `LDRS 1414`, `LDRS 2014`, `LDRS 3104`, `LDRS 3304`, `MN 1104`, `MN 2004`, `MN 2104`, `MN 3005`, `MN 3006`, `MN 3204`, `MN 4204`, `MN 4974`, `PHIL 1304`, `PHIL 3314`, `PHIL 4334`

### 1. Course menu: Core Area 3: Economics. A list of eligible alternatives f (`MINOR-PHILOSOPHY-POLITICS-ECONOMICS-R010`, 21 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-PHILOSOPHY-POLITICS-ECONOMICS-R010` in `requirements`.

  `AAEC 1005`, `AAEC 4135`, `BDS 3134`, `ECON 1104`, `ECON 1204`, `ECON 2005`, `ECON 2025H`, `ECON 3004`, `ECON 3104`, `ECON 3254`, `ECON 3884`, `ECON 4014`, `ECON 4044`, `ECON 4074`, `ECON 4124`, `ECON 4214`, `ECON 4424`, `ECON 4434`, `PPE 1214`, `PPE 3024`, `PSYC 4454`

### 1. Course menu: Applied Area 1: Business. A list of eligible alternatives (`MINOR-PHILOSOPHY-POLITICS-ECONOMICS-R011`, 26 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-PHILOSOPHY-POLITICS-ECONOMICS-R011` in `requirements`.

  `ACIS 1004`, `ACIS 2024`, `HTM 2314`, `MGT 1104`, `MGT 2114`, `MGT 2504`, `MGT 2614`, `MGT 3074`, `MGT 3304`, `MGT 3324`, `MGT 3334`, `MGT 3344`, `MGT 3404`, `MGT 3444`, `MGT 3614`, `MGT 4084`, `MGT 4314`, `MGT 4334`, `MKTG 3104`, `MKTG 3104H`, `MKTG 3504`, `MKTG 4304`, `MKTG 4554`, `MKTG 4644`, `MKTG 4704`, `PPE 4964`

### 1. Course menu: Minor and Electives. A list of eligible alternatives for  (`MINOR-PHILOSOPHY-R005`, 26 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-PHILOSOPHY-R005` in `requirements`.

  `PHIL 1204`, `PHIL 1304`, `PHIL 1504`, `PHIL 1604`, `PHIL 2115`, `PHIL 2125`, `PHIL 2126`, `PHIL 2304`, `PHIL 2314`, `PHIL 3015`, `PHIL 3016`, `PHIL 3024`, `PHIL 3314`, `PHIL 3324`, `PHIL 3334`, `PHIL 3414`, `PHIL 3454`, `PHIL 3614`, `PHIL 4014`, `PHIL 4204`, `PHIL 4214`, `PHIL 4224`, `PHIL 4304`, `PHIL 4334`, `PHIL 4604`, `PHIL 4614`

### 1. Select two of the following: (`MINOR-PSYCHOLOGY-R005`, 20 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-PSYCHOLOGY-R005` in `requirements`.

  `BDS 4194`, `NEUR 4454`, `PSYC 3014`, `PSYC 3024`, `PSYC 3034`, `PSYC 3054`, `PSYC 3094`, `PSYC 4024`, `PSYC 4034`, `PSYC 4044`, `PSYC 4054`, `PSYC 4064`, `PSYC 4074`, `PSYC 4084`, `PSYC 4094`, `PSYC 4114`, `PSYC 4134`, `PSYC 4154`, `PSYC 4974`, `PSYC 4994`

### 1. III. Select at least 3 credit hours of the following: (`MINOR-QUANTUM-INFORMATION-SCIENCE-ENGINEERING-R007`, 23 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-QUANTUM-INFORMATION-SCIENCE-ENGINEERING-R007` in `requirements`.

  `CHEM 3616`, `CS 1064`, `CS 2064`, `CS 2114`, `CS 3114`, `ECE 2024`, `ECE 2214`, `ECE 2514`, `ECE 2714`, `ECE 3105`, `ECE 3134`, `ECE 3214`, `ECE 3604`, `ECE 3614`, `ECE 3714`, `MATH 3034`, `MATH 3144`, `MSE 2054`, `MSE 3204`, `PHYS 3314`, `PHYS 3324`, `PHYS 3406`, `STAT 3654`

### 1. IV. Select at least 2 credit hours of the following: (`MINOR-QUANTUM-INFORMATION-SCIENCE-ENGINEERING-R008`, 23 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-QUANTUM-INFORMATION-SCIENCE-ENGINEERING-R008` in `requirements`.

  `ADS 5525`, `ADS 5526`, `CHEM 4404`, `CS 4104`, `CS 4134`, `CS 4824`, `ECE 4104`, `ECE 4134`, `ECE 4234`, `ECE 4424`, `ECE 4634`, `ECE 5634`, `MATH 4175`, `MATH 4176`, `MATH 4414`, `MATH 4445`, `PHYS 4264`, `PHYS 4315`, `PHYS 4455`, `PHYS 4456`, `PHYS 4554`, `PHYS 5455`, `STAT 4654`

### 1. Select one of the following: (`MINOR-SCIENCE-TECHNOLOGY-LAW-R006`, 20 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-SCIENCE-TECHNOLOGY-LAW-R006` in `requirements`.

  `AAEC 3314`, `AAEC 3604`, `CEE 3104`, `CEE 4804`, `COMM 4024`, `HIST 3705`, `HIST 3706`, `MSE 1004`, `PHIL 4604`, `PHIL 4614`, `PSCI 3334`, `STL 4324`, `STL 4334`, `STS 1504`, `STS 2154`, `STS 3104`, `UAP 3344`, `UAP 3354`, `UAP 4344`, `UAP 4754`

### 1. Select two of the following: (`MINOR-SCIENCE-TECHNOLOGY-SOCIETY-R003`, 25 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-SCIENCE-TECHNOLOGY-SOCIETY-R003` in `requirements`.

  `HIST 2054`, `HIST 2715`, `HIST 3705`, `HIST 3734`, `RLCL 2464`, `SOC 2604`, `STS 2154`, `STS 2254`, `STS 2444`, `STS 2454`, `STS 2716`, `STS 2974`, `STS 3104`, `STS 3124`, `STS 3284`, `STS 3314`, `STS 3334`, `STS 3706`, `STS 4324`, `STS 4334`, `STS 4754`, `STS 4964`, `STS 4974`, `STS 4994`, `WGS 4704`

### 1. Select two of the following: (`MINOR-SCIENCE-TECHNOLOGY-SOCIETY-R004`, 34 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-SCIENCE-TECHNOLOGY-SOCIETY-R004` in `requirements`.

  `ALS 2204`, `BIOL 2404`, `ENGE 2094`, `ENGL 3534`, `ENGL 3764`, `ENGL 3844`, `ENGL 4824`, `FREC 1004`, `GEOG 1084`, `GEOG 3104`, `GEOG 4074`, `HIST 3144`, `HIST 3624`, `HIST 3714`, `HIST 3724`, `IS 3044`, `IS 3054`, `JMC 4344`, `NR 1115`, `NR 1116`, `PHIL 1604`, `PHIL 3334`, `PHIL 4604`, `PHIL 4614`, `PSCI 3194`, `PSCI 3344`, `PSCI 4074`, `SPIA 2554`, `SPIA 3554`, `STL 2304`, `STL 4304`, `UAP 3224`, `UAP 3354`, `UAP 4264`

### 1 . Select a minimum of 9 credits of the following: (`MINOR-WAR-SOCIETY-R001`, 24 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-WAR-SOCIETY-R001` in `requirements`.

  `HIST 2534`, `HIST 3014`, `HIST 3054`, `HIST 3254`, `HIST 3274`, `HIST 3284`, `HIST 3304`, `HIST 3314`, `HIST 3364`, `HIST 3374`, `HIST 3484`, `HIST 3534`, `HIST 3544`, `HIST 3564`, `HIST 3604`, `HIST 3614`, `HIST 3644`, `HIST 3654`, `HIST 3664`, `HIST 3714`, `NDIG 3174`, `RLCL 3344`, `RLCL 3494`, `RLCL 3504`

### 1¡. Select up to six hours of the following: (`MINOR-WAR-SOCIETY-R004`, 26 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-WAR-SOCIETY-R004` in `requirements`.

  `AS 4215`, `FST 2044`, `GEOG 2034`, `IS 2474`, `MGT 3804`, `MN 2104`, `MN 3204`, `MN 4204`, `MS 4006`, `PSCI 3134`, `PSCI 3135`, `PSCI 3136`, `PSCI 3184`, `PSCI 3564`, `PSCI 3634`, `PSCI 3694`, `PSCI 3704`, `PSCI 3734`, `PSCI 3795`, `PSCI 3796`, `PSCI 4024`, `PSCI 4734`, `PSVP 2044`, `PSVP 2444`, `SOC 3854`, `SOC 4044`

### 1¢. Choose four of the following (`MINOR-WOMENS-GENDER-SEXUALITY-STUDIES-R008`, 31 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `MINOR-WOMENS-GENDER-SEXUALITY-STUDIES-R008` in `requirements`.

  `AFST 2734`, `APS 4034`, `ENGL 3134`, `ENGL 3364`, `ENGL 4684`, `HD 2314`, `HD 3114`, `HIST 2224`, `HIST 3164`, `HUM 4124`, `PSCI 3256`, `RLCL 2204`, `RLCL 2514`, `RLCL 3014`, `SOC 2264`, `SOC 3014`, `SOC 3614`, `SOC 3714`, `SOC 4054`, `STS 4304`, `STS 4334`, `STS 4704`, `WGS 2224`, `WGS 2284`, `WGS 2974`, `WGS 3004`, `WGS 3214`, `WGS 4754`, `WGS 4954`, `WGS 4974`, `WGS 4994`

### 1£. Select 3 of the following courses. At least 6 credit hours must be at  (`NANOMEDICINE-BS-R025`, 40 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `NANOMEDICINE-BS-R025` in `requirements`.

  `BCHM 3114`, `BCHM 4116`, `BCHM 4784`, `BIOL 2004`, `BIOL 2604`, `BIOL 3134`, `BIOL 3404`, `BIOL 3774`, `BIOL 4664`, `BIOL 4674`, `BIOL 4704`, `BIOL 4734`, `BIOL 4874`, `BIOL 4884`, `BMSP 2135`, `BMSP 2136`, `CHEM 4444`, `CHEM 4514`, `CHEM 4554`, `FST 4504`, `NEUR 2025`, `NEUR 2026`, `NEUR 2554`, `NEUR 3084`, `NEUR 3144`, `NEUR 3774`, `NEUR 3844`, `NEUR 3914`, `NEUR 4034`, `NEUR 4314`, `NEUR 4514`, `PHS 4064`, `PSYC 2064`, `SBIO 4424`, `SYSB 2024`, `SYSB 2034`, `SYSB 3035`, `SYSB 3036`, `SYSB 3115`, `SYSB 3116`

### 1¤. Take 27 credits from the following: (`NEUROSCIENCE-BS-COGNITIVE-BEHAVIORAL-NEUROSCIENCE-R012`, 40 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `NEUROSCIENCE-BS-COGNITIVE-BEHAVIORAL-NEUROSCIENCE-R012` in `requirements`.

  `BIOL 1115`, `BIOL 1116`, `CHEM 1045`, `CHEM 1046`, `CHEM 2535`, `CHEM 2536`, `CHEM 2545`, `CHEM 2546`, `CHEM 4615`, `CHEM 4616`, `NEUR 2074`, `NEUR 2364`, `NEUR 2464`, `NEUR 2554`, `NEUR 2594`, `NEUR 3034`, `NEUR 3054`, `NEUR 3074`, `NEUR 3234`, `NEUR 3604`, `NEUR 3704`, `NEUR 3774`, `NEUR 3844`, `NEUR 3944`, `NEUR 4034`, `NEUR 4054`, `NEUR 4064`, `NEUR 4314`, `NEUR 4514`, `NEUR 4594`, `NEUR 4814`, `NEUR 4914`, `NEUR 4994`, `PHYS 2205`, `PHYS 2206`, `PHYS 2215`, `PHYS 2216`, `PHYS 4714`, `PSYC 4454`, `STAT 3616`

### 1¥. Select 15 credits of the following: (`NEUROSCIENCE-BS-COMPUTATIONAL-SYSTEMS-NEUROSCIENCE-R015`, 37 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `NEUROSCIENCE-BS-COMPUTATIONAL-SYSTEMS-NEUROSCIENCE-R015` in `requirements`.

  `CHEM 1045`, `CHEM 1046`, `CHEM 2535`, `CHEM 2536`, `CHEM 2545`, `CHEM 2546`, `CHEM 4615`, `CHEM 4616`, `CS 2064`, `MATH 2114`, `MATH 2214`, `NEUR 2074`, `NEUR 2364`, `NEUR 2464`, `NEUR 2554`, `NEUR 2594`, `NEUR 3034`, `NEUR 3054`, `NEUR 3074`, `NEUR 3144`, `NEUR 3594`, `NEUR 3604`, `NEUR 3704`, `NEUR 3774`, `NEUR 3914`, `NEUR 3944`, `NEUR 4034`, `NEUR 4054`, `NEUR 4064`, `NEUR 4314`, `NEUR 4514`, `NEUR 4594`, `NEUR 4814`, `NEUR 4914`, `NEUR 4994`, `PHYS 4714`, `PSYC 4454`

### 1¦. Select two of the following: (`PHILOSOPHY-BA-PRE-MEDICAL-PROFESSIONS-R008`, 25 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `PHILOSOPHY-BA-PRE-MEDICAL-PROFESSIONS-R008` in `requirements`.

  `ADV 4324`, `ENGL 3154`, `ENGL 3534`, `GEOG 4074`, `HD 2014`, `HD 3114`, `HIST 3624`, `HIST 3714`, `HIST 3724`, `HNFE 3634`, `NEUR 2464`, `PHS 2004`, `PHS 3014`, `PHS 3534`, `PHS 4014`, `PHS 4044`, `PSYC 3054`, `SOC 3714`, `SOC 4414`, `SOC 4704`, `SOC 4714`, `STS 2154`, `STS 3284`, `STS 3314`, `STS 4334`

### 1§. Course menu: Focus Area 1: Moral, Political, Legal, and Economic Thoug (`PHILOSOPHY-POLITICS-ECONOMICS-BA-R031`, 29 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `PHILOSOPHY-POLITICS-ECONOMICS-BA-R031` in `requirements`.

  `ECON 2005`, `ECON 2006`, `ECON 2025H`, `ECON 2026H`, `ECON 3034`, `ECON 3214`, `ECON 4044`, `PHIL 1504`, `PHIL 2125`, `PHIL 2126`, `PHIL 2304`, `PHIL 4334`, `PPE 2024`, `PPE 3016`, `PPE 3024`, `PPE 3314`, `PPE 4304`, `PPE 4964`, `PSCI 1014`, `PSCI 1014H`, `PSCI 2014`, `PSCI 2074`, `PSCI 3334`, `PSCI 3354`, `PSCI 3364`, `PSCI 3764`, `PSCI 4324`, `PSCI 4724`, `UAP 3774`

### 1¨. Course menu: Focus Area 2: Global Political Economy. A list of eligibl (`PHILOSOPHY-POLITICS-ECONOMICS-BA-R032`, 37 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `PHILOSOPHY-POLITICS-ECONOMICS-BA-R032` in `requirements`.

  `AAEC 4135`, `AAEC 4136`, `ECON 2005`, `ECON 2006`, `ECON 2025H`, `ECON 2026H`, `ECON 3214`, `ECON 3314`, `ECON 4074`, `ECON 4124`, `ECON 4144`, `IS 2054`, `IS 2064`, `IS 2084`, `IS 2134`, `IS 3144`, `IS 3165`, `IS 3166`, `IS 3175`, `IS 3176`, `IS 3634`, `IS 3804`, `IS 3814`, `IS 3854`, `IS 4054`, `IS 4064`, `PHIL 2304`, `PPE 2024`, `PPE 3016`, `PPE 4304`, `PPE 4964`, `PSCI 1004`, `PSCI 1014`, `PSCI 1014H`, `PSCI 2014`, `PSCI 3354`, `UAP 3344`

### 1©. Course menu: Focus Area 3: Justice, Policy, and Governance. A list of  (`PHILOSOPHY-POLITICS-ECONOMICS-BA-R033`, 42 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `PHILOSOPHY-POLITICS-ECONOMICS-BA-R033` in `requirements`.

  `ECON 2005`, `ECON 2006`, `ECON 2025H`, `ECON 2026H`, `ECON 3034`, `ECON 3144`, `ECON 3154`, `ECON 3214`, `ECON 4014`, `ECON 4044`, `ECON 4054`, `ECON 4074`, `ECON 4084`, `ECON 4214`, `IS 3044`, `IS 3144`, `IS 3154`, `IS 3374`, `IS 3624`, `IS 4034`, `IS 4174`, `IS 4714`, `PHIL 1604`, `PHIL 2304`, `PHIL 2314`, `PHIL 3334`, `PHIL 3614`, `PPE 2024`, `PPE 3016`, `PPE 3024`, `PPE 3314`, `PPE 4304`, `PPE 4964`, `PSCI 1014`, `PSCI 1014H`, `PSCI 2014`, `PSCI 2074`, `PSCI 3255`, `PSCI 3256`, `PSCI 3724`, `UAP 3444`, `UAP 3744`

### 1ª. Course menu: Focus Area 4: Data, Decisions, and Behavior. A list of el (`PHILOSOPHY-POLITICS-ECONOMICS-BA-R034`, 43 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `PHILOSOPHY-POLITICS-ECONOMICS-BA-R034` in `requirements`.

  `BDS 2005`, `BDS 2006`, `BDS 3134`, `BDS 4194`, `CMDA 4314`, `ECON 2005`, `ECON 2025H`, `ECON 3054`, `ECON 3254`, `ECON 4304`, `ECON 4424`, `ECON 4434`, `ECON 4864`, `IS 1024`, `IS 3194`, `IS 3704`, `IS 4714`, `JMC 3244`, `MGT 3444`, `MGT 4334`, `PHIL 1204`, `PHIL 1504`, `PHIL 1604`, `PHIL 4614`, `PPE 2024`, `PPE 3016`, `PPE 4964`, `PSCI 1014`, `PSCI 1014H`, `PSCI 2014`, `PSCI 3214`, `PSCI 3224`, `PSCI 3234`, `PSCI 3314`, `PSCI 3324`, `PSCI 3414`, `PSCI 4214`, `PSCI 4314`, `PSCI 4414`, `PSYC 4454`, `UAP 3434`, `UAP 3714`, `UAP 3744`

### 1«. Course menu: Focus Area 5: Social, Political, and Economic Entrepreneu (`PHILOSOPHY-POLITICS-ECONOMICS-BA-R035`, 51 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `PHILOSOPHY-POLITICS-ECONOMICS-BA-R035` in `requirements`.

  `BDS 3134`, `ECON 2005`, `ECON 2025H`, `ECON 3054`, `ECON 3154`, `ECON 3204`, `ECON 3214`, `ECON 3254`, `ECON 4044`, `ECON 4084`, `ECON 4124`, `HTM 2314`, `IDS 4094`, `IS 1024`, `IS 3144`, `IS 3154`, `IS 4714`, `JMC 3244`, `MGT 1104`, `MGT 2064`, `MGT 2114`, `MGT 2504`, `MGT 2614`, `MGT 3064`, `MGT 3074`, `MGT 3084`, `MGT 3094`, `MGT 3304`, `MGT 3324`, `MGT 3334`, `MGT 3344`, `MGT 3404`, `MGT 3444`, `MGT 3604`, `MGT 3614`, `MGT 4064`, `MGT 4084`, `MGT 4314`, `MGT 4334`, `PPE 3024`, `PPE 3314`, `PPE 4304`, `PPE 4964`, `PSCI 1014`, `PSCI 1014H`, `PSCI 2014`, `PSCI 3224`, `PSCI 4314`, `PSCI 4414`, `UAP 3444`, `UAP 3714`

### 1¬. Select one of the following: (`POLITICAL-SCIENCE-BA-LEGAL-STUDIES-R008`, 21 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `POLITICAL-SCIENCE-BA-LEGAL-STUDIES-R008` in `requirements`.

  `CS 4164`, `IS 4024`, `IS 4054`, `IS 4064`, `IS 4074`, `IS 4174`, `IS 4614`, `IS 4714`, `PHIL 3015`, `PPE 3016`, `PSCI 4214`, `PSCI 4314`, `PSCI 4324`, `PSCI 4414`, `PSCI 4514`, `PSCI 4724`, `PSCI 4754`, `PSCI 4974`, `PSCI 4974H`, `PSCI 4994`, `PSCI 4994H`

### 1­. Select four of the following: (`POLITICAL-SCIENCE-BA-LEGAL-STUDIES-R013`, 27 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `POLITICAL-SCIENCE-BA-LEGAL-STUDIES-R013` in `requirements`.

  `AAEC 3314`, `AAEC 3604`, `COMM 4024`, `CRIM 3414`, `CRIM 3434`, `CRIM 4224`, `CRIM 4374`, `CRIM 4424`, `CRIM 4454`, `CRIM 4474`, `CRIM 4484`, `CRIM 4504`, `ENGL 3684`, `FIN 3054`, `FIN 4004`, `FIN 4014`, `HTM 4474`, `JMC 4344`, `PHIL 4334`, `REAL 4754`, `SOC 4404`, `STL 4304`, `STL 4314`, `STL 4324`, `STL 4334`, `UAP 4344`, `UAP 4754`

### 1®. Select one of the following: (`POLITICAL-SCIENCE-BA-NATIONAL-SECURITY-STUDIES-R008`, 21 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `POLITICAL-SCIENCE-BA-NATIONAL-SECURITY-STUDIES-R008` in `requirements`.

  `CS 4164`, `FREC 4174`, `IS 4024`, `IS 4054`, `IS 4064`, `IS 4074`, `IS 4614`, `IS 4714`, `PHIL 3015`, `PPE 3016`, `PSCI 4214`, `PSCI 4314`, `PSCI 4324`, `PSCI 4414`, `PSCI 4514`, `PSCI 4724`, `PSCI 4754`, `PSCI 4974`, `PSCI 4974H`, `PSCI 4994`, `PSCI 4994H`

### 1¯. Select three of the following: (`POLITICAL-SCIENCE-BA-NATIONAL-SECURITY-STUDIES-R009`, 27 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `POLITICAL-SCIENCE-BA-NATIONAL-SECURITY-STUDIES-R009` in `requirements`.

  `GEOG 3844`, `IS 3104`, `IS 3114`, `IS 3125`, `IS 3126`, `IS 3134`, `IS 3135`, `IS 3136`, `IS 3194`, `IS 3624`, `IS 3625`, `IS 3626`, `IS 3694`, `IS 3704`, `IS 3734`, `IS 3795`, `IS 3796`, `IS 3825`, `IS 3934`, `IS 4034`, `IS 4074`, `IS 4734`, `IS 4736`, `IS 4744`, `PSCI 3314`, `PSCI 3324`, `PSCI 3564`

### 1°. Select four of the following: (`POLITICAL-SCIENCE-BA-NATIONAL-SECURITY-STUDIES-R011`, 29 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `POLITICAL-SCIENCE-BA-NATIONAL-SECURITY-STUDIES-R011` in `requirements`.

  `ARBC 3274`, `AS 4215`, `AS 4216`, `GEOG 4314`, `GEOS 4084`, `GEOS 4354`, `HIST 3254`, `HIST 3374`, `HIST 3484`, `HIST 3534`, `HIST 3544`, `HIST 3554`, `HIST 3564`, `HIST 3594`, `HIST 3644`, `HIST 3654`, `HIST 3664`, `IS 4044`, `JUD 3494`, `MGT 3804`, `MN 3005`, `MN 3006`, `MN 3204`, `MN 4204`, `MS 3005`, `MS 3006`, `PSCI 3034`, `RLCL 3204`, `SOC 3504`

### 1±. Select one of the following: (`POLITICAL-SCIENCE-BA-R008`, 21 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `POLITICAL-SCIENCE-BA-R008` in `requirements`.

  `CS 4164`, `IS 4024`, `IS 4054`, `IS 4064`, `IS 4074`, `IS 4174`, `IS 4614`, `IS 4714`, `PHIL 3015`, `PPE 3016`, `PSCI 4214`, `PSCI 4314`, `PSCI 4324`, `PSCI 4414`, `PSCI 4514`, `PSCI 4724`, `PSCI 4754`, `PSCI 4974`, `PSCI 4974H`, `PSCI 4994`, `PSCI 4994H`

### 1². Select one of the following: (`POLITICAL-SCIENCE-BA-SOCIAL-POLITICAL-JUSTICE-R008`, 21 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `POLITICAL-SCIENCE-BA-SOCIAL-POLITICAL-JUSTICE-R008` in `requirements`.

  `CS 4164`, `IS 4024`, `IS 4054`, `IS 4064`, `IS 4074`, `IS 4174`, `IS 4614`, `IS 4714`, `PHIL 3015`, `PPE 3016`, `PSCI 4214`, `PSCI 4314`, `PSCI 4324`, `PSCI 4414`, `PSCI 4514`, `PSCI 4724`, `PSCI 4754`, `PSCI 4974`, `PSCI 4974H`, `PSCI 4994`, `PSCI 4994H`

### 1³. Select three of the following: (`POLITICAL-SCIENCE-BA-SOCIAL-POLITICAL-JUSTICE-R009`, 27 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `POLITICAL-SCIENCE-BA-SOCIAL-POLITICAL-JUSTICE-R009` in `requirements`.

  `IS 3064`, `IS 3154`, `IS 3175`, `IS 3176`, `IS 3384`, `IS 3394`, `IS 3634`, `IS 4054`, `IS 4064`, `NDIG 3684`, `PSCI 3255`, `PSCI 3256`, `PSCI 3334`, `PSCI 3364`, `PSCI 3424`, `PSCI 3434`, `PSCI 3724`, `PSCI 3754`, `PSCI 3764`, `PSCI 3784`, `PSCI 4324`, `PSCI 4414`, `UAP 3344`, `UAP 3444`, `UAP 3714`, `UAP 3744`, `UAP 3774`

### 1´. Select four of the following: (`POLITICAL-SCIENCE-BA-SOCIAL-POLITICAL-JUSTICE-R011`, 64 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `POLITICAL-SCIENCE-BA-SOCIAL-POLITICAL-JUSTICE-R011` in `requirements`.

  `AFST 3454`, `ALCE 4304`, `APS 3624`, `CRIM 3434`, `ECON 3034`, `ECON 4014`, `ECON 4044`, `ECON 4214`, `ENGL 3144`, `ENGL 3644`, `ENGL 3654`, `ENGL 3684`, `ENGL 3734`, `ENGL 3834`, `GEOG 3104`, `GEOG 3244`, `HD 3024`, `HD 3114`, `HD 4324`, `HIST 3105`, `HIST 3106`, `HIST 3144`, `HIST 3554`, `IS 4044`, `JMC 4064`, `JMC 4264`, `JMC 4334`, `JMC 4344`, `NDIG 3174`, `NDIG 3804`, `PHIL 3324`, `PHIL 3334`, `PHS 3654`, `PHS 4044`, `PHS 4094`, `PPE 3024`, `PPE 3314`, `PPE 4304`, `PSVP 4104`, `RLCL 3494`, `SOC 3004`, `SOC 3014`, `SOC 3314`, `SOC 3404`, `SOC 3614`, `SOC 4404`, `SOC 4444`, `SOC 4704`, `SOC 4714`, `SPIA 4454`, `SPIA 4464`, `STS 3104`, `STS 3284`, `STS 3314`, `STS 3334`, `STS 4304`, `UAP 3354`, `UAP 3464`, `UAP 4344`, `UAP 4374`, `UAP 4754`, `WGS 3134`, `WGS 3214`, `WGS 4704`

### 1µ. Select three of the following: (`PUBLIC-RELATIONS-BA-R015`, 12 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `PUBLIC-RELATIONS-BA-R015` in `requirements`.

  `CMST 3124`, `COMM 4204`, `COMM 4994`, `JMC 4044`, `JMC 4064`, `JMC 4264`, `PR 3034`, `PR 3324`, `PR 3334`, `PR 3344`, `PR 4074`, `PR 4364`

### 1¶. Select one of the following: (`SPORTS-MEDIA-ANALYTICS-BA-R017`, 14 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `SPORTS-MEDIA-ANALYTICS-BA-R017` in `requirements`.

  `COMM 4204`, `JMC 1114`, `JMC 3114`, `JMC 3304`, `JMC 3324`, `JMC 3334`, `JMC 4064`, `JMC 4094`, `JMC 4114`, `JMC 4144`, `JMC 4264`, `JMC 4274`, `JMC 4344`, `PR 3344`

### 1·. Select four of the following (at least two must be STAT) (`STATISTICAL-DATA-SCIENCE-R025`, 25 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `STATISTICAL-DATA-SCIENCE-R025` in `requirements`.

  `AAEC 4804`, `BIT 3424`, `BIT 3434`, `BIT 4544`, `CMDA 3274`, `CMDA 4274`, `CMDA 4664`, `CS 4234`, `CS 4824`, `ECE 4424`, `GEOG 4314`, `GEOS 4354`, `ISE 4404`, `MATH 3224`, `MATH 4454`, `STAT 3204`, `STAT 3504`, `STAT 4364`, `STAT 4504`, `STAT 4514`, `STAT 4534`, `STAT 4584`, `STAT 4734`, `STAT 4744`, `STAT 4964`

### 1¸. Select four of the following (at least two must be STAT) (`STATISTICAL-METHODS-THEORY-R028`, 23 candidates)

- [ ] Pull the offering terms for the candidates below, then pick from what is actually scheduled. Full rows with credits and prerequisites are in the `courses` tab; the requirement's own row is `STATISTICAL-METHODS-THEORY-R028` in `requirements`.

  `AAEC 4804`, `CMDA 3274`, `CMDA 4274`, `CMDA 4664`, `CS 4234`, `CS 4654`, `CS 4824`, `ECE 4424`, `ISE 4404`, `MATH 3134`, `MATH 4144`, `MATH 4225`, `MATH 4454`, `STAT 3204`, `STAT 3504`, `STAT 4364`, `STAT 4504`, `STAT 4514`, `STAT 4534`, `STAT 4734`, `STAT 4744`, `STAT 4964`, `STAT 4994`

## 2. Sources

Every URL in the scrape plan fetched successfully -- 453 of 453, no failures outstanding. (An earlier build reported registrar.vt.edu, econ.vt.edu and pamplin.vt.edu as dead hosts; they were not. Those hosts publish AAAA records and the build machine's IPv6 route to VT was black-holed, so every request hung until the read timeout while catalog.vt.edu -- which has no AAAA record -- worked fine. `scrape.py` now prefers IPv4.)

Resolved since the last build:

- [x] **OQ-003** -- RESOLVED by https://www.registrar.vt.edu/dates-deadlines/Change_of_Major_Dates.html -- registrar.vt.edu is reachable; the earlier timeouts were a black-holed IPv6 route on the build machine, not a dead host, and scrape.py now prefers IPv4. Cached: the academic calendar, the change-of-major date table, graduation policies, and the checksheets index. The restricted-majors list is not at the URL the catalog links to (that is a genuine 404) -- it is a table on the Change of Major Dates page, and it lists Pamplin once, for 'All Pamplin Majors', pointing at one college-wide page. Still missing: the checksheets index carries nothing for Economics and nothing newer than 2023-24.
- [x] **OQ-005** -- RESOLVED by https://pamplin.vt.edu/students/advising/change-major.html -- pamplin.vt.edu is reachable again (same IPv6 cause). admission_gates is now parsed from the college-wide change-of-major page plus the registrar's date table: 3.0 business GPA, 3.0 overall VT GPA, ACIS 2115/2116 and ECON 2005/2006 at C- or better with at least two taken at Virginia Tech, competitive review against space availability, acceptance not guaranteed. No field is UNVERIFIED any more.

Still missing, and why it matters:

- [ ] **OQ-004** -- econ.vt.edu is reachable again and its undergraduate page is cached, but that page does not publish the Economics department's own satisfactory-progress rules: there is no ECON-courses-per-year minimum and no departmental repeat limit anywhere on it. The rules the build spec expects may not be on the public web. Only the university-wide 36/72/96 attempted-hour checkpoints are captured in policies. _(blocks: whether a student is meeting departmental continuation requirements independent of credit count)_

## 3. Advisor agenda -- open questions

The full list lives in the `open_questions` tab (200 rows, of which 198 are still open; the 2 resolved ones appear in section 2 and are not repeated here). Grouped by who can answer it:

### economics undergraduate advisor (1)

- [ ] **OQ-004** (`source_unreachable`) -- econ.vt.edu is reachable again and its undergraduate page is cached, but that page does not publish the Economics department's own satisfactory-progress rules: there is no ECON-courses-per-year minimum and no departmental repeat limit anywhere on it. The rules the build spec expects may not be on the public web. Only the university-wide 36/72/96 attempted-hour checkpoints are captured in policies.

### economics department head / registrar (1)

- [ ] **OQ-001** (`prereq_conflict`) -- Is the MATH 1226 prerequisite on ECON 3104 enforced at registration, or advisory? University policy says many departments enforce prerequisite checking automatically and that instructor consent can override. This decides whether MATH 1026 -- which some degree requirements accept as an alternative calculus course -- is a viable route into ECON 3104 at all.

### academic advisor (1)

- [ ] **OQ-006** (`pathways_suspension`) -- The catalog states Pathways Concept 7 is suspended effective Fall 2025. Confirm what that means for a catalog year earlier than Fall 2025, where Concept 7 was still a live requirement -- whether it is waived, deferred, or unchanged for those students.

### Department of English undergraduate advisor (1)

- [ ] **OQ-007** (`program_identity`) -- No program page in the catalog carries the name 'Professional and Technical Writing'. The Department of English's overview text says the department 'offers majors in English (study in literature, including pre-Law and pre-Education options), Professional and Technical Writing, and Creative Writing', but the only matching program page is titled 'Technical and Scientific Communication Major' (slug technical-scientific-communication-ba), and the related minor is 'Technical and Scientific Communication (TASC) Minor'. The phrase otherwise appears only in the title of ENGL 4474. The catalog never states that the two names are the same program -- it may be a rename in progress, or two different things.

### advisor (93)

- [ ] **OQ-072** (`credit_conflict`) -- BIOLOGICAL-SCIENCES-BS-BIOLOGY-EDUCATION: 'Select 12 credits' states 12 credit hours in its text but 12-11 in the credit column (group: Free Electives). The column is used, because the page's own subtotals add that up.
- [ ] **OQ-076** (`credit_conflict`) -- MEDICINAL-CHEMISTRY-BS: 'Select 3 credits in design or 3 credits in arts or 6 credits in integrated design and arts.' states 3 credit hours in its text but 6 in the credit column (group: Pathways to General Education > Pathways Concept 6 - Critique and Practice in Design and the Arts). The column is used, because the page's own subtotals add that up.
- [ ] **OQ-090** (`credit_conflict`) -- SPANISH-BA: 'Select three credits in Pathway 6a and three credits in Pathway 6d' states 3 credit hours in its text but 6 in the credit column (group: Pathways to General Education > Pathways Concept 6 - Critique and Practice in Design and the Arts). The column is used, because the page's own subtotals add that up.
- [ ] **OQ-093** (`credit_conflict`) -- PHILOSOPHY-POLITICS-ECONOMICS-BA: 'Select 6 hours in Pathways Concept 3 - Reasoning in the Social Sciences' states 6 credit hours in its text but 3 in the credit column (group: Pathways to General Education > Pathways Concept 3 - Reasoning in the Social Sciences). The column is used, because the page's own subtotals add that up.
- [ ] **OQ-101** (`credit_total`) -- MINOR-COMMUNICATING-ENGAGING-SCIENCE: no 'Total Credits' row found on the program page.
- [ ] **OQ-110** (`credit_total`) -- MINOR-GLOBAL-DEVELOPMENT-POLITICAL-ECONOMY: no 'Total Credits' row found on the program page.
- [ ] **OQ-114** (`credit_total`) -- MINOR-LIBERAL-ARTS-BUSINESS-INTEGRATION: no 'Total Credits' row found on the program page.
- [ ] **OQ-115** (`credit_conflict`) -- MINOR-MATERIALS-SOCIETY: 'Select three credits from each of the following sections for a total of nine credits:' states 3 credit hours in its text but 9 in the credit column (group: II. Restricted Electives). The column is used, because the page's own subtotals add that up.
- [ ] **OQ-117** (`credit_conflict`) -- MINOR-PEACE-STUDIES-SOCIAL-JUSTICE: 'Select three credits from each of the areas:' states 3 credit hours in its text but 12 in the credit column (group: Elective Courses (Must take at least 3 credits at the 3000-/4000-level)). The column is used, because the page's own subtotals add that up.
- [ ] **OQ-119** (`credit_total`) -- MINOR-THEATRE-ARTS: no 'Total Credits' row found on the program page.
- [ ] **OQ-125** (`menu_link`) -- ACCOUNTING--BUSINESS-ANALYSIS: 5 course menu(s) on the program page -- Accounting Specialization > Group 1: Financial Accounting & Auditing, Accounting Specialization > Group 2: Tax, Accounting Specialization > Group 3: Information Systems & Controls, Pathway 1a > Select one of the following:, Pathway 2 > Select one of the following: -- could not be matched to exactly one requirement by name, so their courses are not attached to a parent requirement. Each menu is still a queryable row of its own (req_kind = menu) with its courses in req_satisfiers; what is unverified is which requirement draws on which menu.
- [ ] **OQ-126** (`menu_link`) -- ACCOUNTING-AND-INFORMATION-SYSTEMS: 2 course menu(s) on the program page -- Pathway 1a > Select one of the following:, Pathway 2 > Select one of the following: -- could not be matched to exactly one requirement by name, so their courses are not attached to a parent requirement. Each menu is still a queryable row of its own (req_kind = menu) with its courses in req_satisfiers; what is unverified is which requirement draws on which menu.
- [ ] **OQ-127** (`menu_link`) -- ADVERTISING-BA: 2 course menu(s) on the program page -- Major Restricted Electives -- could not be matched to exactly one requirement by name, so their courses are not attached to a parent requirement. Each menu is still a queryable row of its own (req_kind = menu) with its courses in req_satisfiers; what is unverified is which requirement draws on which menu.
- [ ] **OQ-128** (`menu_link`) -- BUSINESS-INFORMATION-TECHNOLOGY-BS-COMPUTER-BASED-DECISION-SUPPORT-SYSTEMS: 1 course menu(s) on the program page -- BIT DSS Electives > Select two of the following: -- could not be matched to exactly one requirement by name, so their courses are not attached to a parent requirement. Each menu is still a queryable row of its own (req_kind = menu) with its courses in req_satisfiers; what is unverified is which requirement draws on which menu.
- [ ] **OQ-129** (`menu_link`) -- BUSINESS-INFORMATION-TECHNOLOGY-BS-CYBERSECURITY-MANAGEMENT-ANALYTICS: 1 course menu(s) on the program page -- CMA Electives > Select two of the following: -- could not be matched to exactly one requirement by name, so their courses are not attached to a parent requirement. Each menu is still a queryable row of its own (req_kind = menu) with its courses in req_satisfiers; what is unverified is which requirement draws on which menu.
- [ ] **OQ-130** (`menu_link`) -- BUSINESS-INFORMATION-TECHNOLOGY-BS-OPERATIONS-SUPPLY-CHAIN-MANAGEMENT: 1 course menu(s) on the program page -- BIT OSM Electives > Select two of the following: -- could not be matched to exactly one requirement by name, so their courses are not attached to a parent requirement. Each menu is still a queryable row of its own (req_kind = menu) with its courses in req_satisfiers; what is unverified is which requirement draws on which menu.
- [ ] **OQ-131** (`menu_link`) -- COMMUNICATION-BA: 1 course menu(s) on the program page -- Major Restricted Electives -- could not be matched to exactly one requirement by name, so their courses are not attached to a parent requirement. Each menu is still a queryable row of its own (req_kind = menu) with its courses in req_satisfiers; what is unverified is which requirement draws on which menu.
- [ ] **OQ-132** (`menu_link`) -- ENVIRONMENT-DEVELOPMENT-AND-GLOBAL-ECONOMY-MAJOR: 5 course menu(s) on the program page -- Elective Courses for the Major, International Studies > No more than 3 credits from the following:, International Studies > No more than 9 credits from the following:, Political Science > No more than 3 credits from the following:, Political Science > No more than 9 credits from the following: -- could not be matched to exactly one requirement by name, so their courses are not attached to a parent requirement. Each menu is still a queryable row of its own (req_kind = menu) with its courses in req_satisfiers; what is unverified is which requirement draws on which menu.
- [ ] **OQ-133** (`menu_link`) -- EVENT-EXPERIENCE-MANAGEMENT: 3 course menu(s) on the program page -- EEMG Electives > Select one of the following (cannot double count with HTM electives):, Global Marketplace > Choose one - can double count with another requirement:, HTM Electives > Select two of the following: -- could not be matched to exactly one requirement by name, so their courses are not attached to a parent requirement. Each menu is still a queryable row of its own (req_kind = menu) with its courses in req_satisfiers; what is unverified is which requirement draws on which menu.
- [ ] **OQ-134** (`menu_link`) -- FINANCE-BS-FINANCIAL-ACCOUNTING: 2 course menu(s) on the program page -- ACIS Electives > Select two of the following:, FFAC Electives > Select two of the following: -- could not be matched to exactly one requirement by name, so their courses are not attached to a parent requirement. Each menu is still a queryable row of its own (req_kind = menu) with its courses in req_satisfiers; what is unverified is which requirement draws on which menu.
- [ ] 44 further machine-generated rows for this person (unparsed prerequisites, ambiguous requirement blocks, retired course codes, catalog-year unknowns). See the `open_questions` tab -- they do not need to be walked through one at a time.

### advisor/registrar (29)

- [ ] 29 further machine-generated rows for this person (unparsed prerequisites, ambiguous requirement blocks, retired course codes, catalog-year unknowns). See the `open_questions` tab -- they do not need to be walked through one at a time.

### registrar (14)

- [ ] **OQ-061** (`noncanonical_course_code`) -- The PSCI course-description page publishes 1 course block(s) whose code does not fit VT's subject + four-digit scheme (PSCI 1XXX3), so they have no course_id and are not rows in the courses tab. These are generic transfer/general-education equivalency placeholders rather than registerable courses.
- [ ] **OQ-066** (`noncanonical_course_code`) -- The SOC course-description page publishes 1 course block(s) whose code does not fit VT's subject + four-digit scheme (SOC 1XXX3), so they have no course_id and are not rows in the courses tab. These are generic transfer/general-education equivalency placeholders rather than registerable courses.
- [ ] **OQ-069** (`noncanonical_course_code`) -- The VT course-description page publishes 1 course block(s) whose code does not fit VT's subject + four-digit scheme (VT 1XX5F), so they have no course_id and are not rows in the courses tab. These are generic transfer/general-education equivalency placeholders rather than registerable courses.
- [ ] **OQ-194** (`catalog_placeholder`) -- XXX 4994: the program page uses this as a satisfier, but it is a CourseLeaf placeholder ('XXXX' subject) that the catalog editors never replaced with a real subject code -- not a retired course.
- [ ] **OQ-195** (`catalog_placeholder`) -- XXXX 3954: the program page uses this as a satisfier, but it is a CourseLeaf placeholder ('XXXX' subject) that the catalog editors never replaced with a real subject code -- not a retired course.
- [ ] **OQ-196** (`catalog_placeholder`) -- XXXX 4964: the program page uses this as a satisfier, but it is a CourseLeaf placeholder ('XXXX' subject) that the catalog editors never replaced with a real subject code -- not a retired course.
- [ ] **OQ-197** (`catalog_placeholder`) -- XXXX 4974: the program page uses this as a satisfier, but it is a CourseLeaf placeholder ('XXXX' subject) that the catalog editors never replaced with a real subject code -- not a retired course.
- [ ] **OQ-198** (`catalog_placeholder`) -- XXXX 4984: the program page uses this as a satisfier, but it is a CourseLeaf placeholder ('XXXX' subject) that the catalog editors never replaced with a real subject code -- not a retired course.
- [ ] **OQ-199** (`catalog_placeholder`) -- XXXX 4994: the program page uses this as a satisfier, but it is a CourseLeaf placeholder ('XXXX' subject) that the catalog editors never replaced with a real subject code -- not a retired course.
- [ ] 5 further machine-generated rows for this person (unparsed prerequisites, ambiguous requirement blocks, retired course codes, catalog-year unknowns). See the `open_questions` tab -- they do not need to be walked through one at a time.

### registrar, via the Timetable of Classes (2)

- [ ] **OQ-002** (`terms_offered`) -- Every row in the courses tab carries terms_offered = UNVERIFIED. The VT Timetable of Classes is login-gated and was deliberately not scraped, so no offering pattern in this workbook is verified. Any claim that a course 'is offered in Spring 2027' has to be checked in the Timetable by hand.
- [ ] **OQ-200** (`restrictions`) -- courses.restrictions carries ENROLLMENT:UNVERIFIED on every row. VT publishes enrollment restrictions (major, class standing, instructor consent) only in the login-gated Timetable, not in the catalog course descriptions, so no course in this workbook has verified restriction data. Crosslisting and repeatability, which the catalog does publish, appear in the same cell as CROSSLIST: and REPEAT: tags.

### registrar/department (56)

- [ ] 56 further machine-generated rows for this person (unparsed prerequisites, ambiguous requirement blocks, retired course codes, catalog-year unknowns). See the `open_questions` tab -- they do not need to be walked through one at a time.

## 4. Catalog data errors worth reporting

Unfilled CourseLeaf placeholders. These appear on program pages as though they were courses, but the subject code is literally `XXXX`/`XXX` -- the catalog editors never substituted a real subject. They are a different defect from a retired course and are tracked under their own `catalog_placeholder` topic in `open_questions`:

- [ ] XXX 4994: the program page uses this as a satisfier, but it is a CourseLeaf placeholder ('XXXX' subject) that the catalog editors never replaced with a real subject code -- not a retired course.
- [ ] XXXX 3954: the program page uses this as a satisfier, but it is a CourseLeaf placeholder ('XXXX' subject) that the catalog editors never replaced with a real subject code -- not a retired course.
- [ ] XXXX 4964: the program page uses this as a satisfier, but it is a CourseLeaf placeholder ('XXXX' subject) that the catalog editors never replaced with a real subject code -- not a retired course.
- [ ] XXXX 4974: the program page uses this as a satisfier, but it is a CourseLeaf placeholder ('XXXX' subject) that the catalog editors never replaced with a real subject code -- not a retired course.
- [ ] XXXX 4984: the program page uses this as a satisfier, but it is a CourseLeaf placeholder ('XXXX' subject) that the catalog editors never replaced with a real subject code -- not a retired course.
- [ ] XXXX 4994: the program page uses this as a satisfier, but it is a CourseLeaf placeholder ('XXXX' subject) that the catalog editors never replaced with a real subject code -- not a retired course.

Course codes published with five digits, which VT's own four-digit scheme does not allow:

- [ ] Catalog lists BIOL 29844, a five-digit course number that does not match VT's four-digit scheme; likely a typo on the BIOL page.
- [ ] Catalog lists BMES 29844, a five-digit course number that does not match VT's four-digit scheme; likely a typo on the BMES page.
- [ ] Catalog lists MSE 29844, a five-digit course number that does not match VT's four-digit scheme; likely a typo on the MSE page.
- [ ] Catalog lists PSCI 29843, a five-digit course number that does not match VT's four-digit scheme; likely a typo on the PSCI page.

226 course codes appear in prerequisite text but have no course description in the 2026-2027 undergraduate catalog. Most are graduate-only courses, which is expected; a handful are typos. Courses whose prerequisites reference one of these carry `confidence = medium` in the `courses` tab. Full list:

| missing code | referenced by |
| --- | --- |
| `AAEC 5124` | `AAEC 6554` |
| `ACIS 3554` | `BIT 3664` |
| `ACIS 4515` | `BIT 5564` |
| `ACIS 5514` | `BIT 5594` |
| `ADS 5525` | `STAT 5526` |
| `AFST 5324` | `AFST 6234` |
| `AHRM 3624` | `RED 4624H` |
| `AHRM 3674` | `RED 4624H` |
| `AINS 1104` | `HUM 4124`, `NDIG 4004`, `SOC 4124` |
| `ALS 5064` | `ALS 5094` |
| `ALS 5104` | `HNFE 5144` |
| `ALS 5344` | `ALS 6314` |
| `AOE 3024` | `AOE 3124`, `AOE 4054`, `ESM 4444` |
| `AOE 3094` | `ESM 3054`, `MSE 2014`, `MSE 3054` |
| `AOE 4134` | `AOE 4140` |
| `ARCH 4755` | `ARCH 5036` |
| `ARCH 4756` | `ARCH 5036` |
| `ARCH 4775` | `ARCH 5056` |
| `ARCH 4776` | `ARCH 5056` |
| `ASPT 5464` | `PSCI 6254` |
| `AT 0134` | `AT 0244` |
| `BC 55514` | `BC 5524` |
| `BCHM 2114` | `BCHM 4115` |
| `BCHM 3124` | `BCHM 4784` |
| `BCHM 5064` | `ALS 5094` |
| `BCHM 5115` | `BCHM 5224` |
| `BIOL 1005` | `BIOL 2404`, `BIOL 3014`, `BIOL 3024`, `BIOL 3254`, `BIOL 3264`, `BIOL 4354` (+12 more) |
| `BIOL 1006` | `BIOL 2404`, `BIOL 3014`, `BIOL 3024`, `BIOL 3254`, `BIOL 3264`, `BIOL 4354` (+12 more) |
| `BIOL 1015` | `ALS 2404`, `BIOL 4354`, `ENT 4354` |
| `BIOL 1016` | `ALS 2404`, `BIOL 4354`, `ENT 4354` |
| `BIOL 1205H` | `ALS 2404`, `BIOL 2404`, `BIOL 3014`, `BIOL 3024`, `BIOL 3254`, `BIOL 3264` (+8 more) |
| `BIOL 1206H` | `ALS 2404`, `BIOL 2404`, `BIOL 3014`, `BIOL 3024`, `BIOL 3254`, `BIOL 3264` (+8 more) |
| `BIOL 2604H` | `BIOL 4624`, `BIOL 4634`, `BIOL 4644`, `BIOL 4664`, `BIOL 4674`, `BIOL 4724` |
| `BIOL 2704H` | `BIOL 4114`, `BIOL 4134`, `BIOL 4564`, `FIW 4244`, `FIW 4334`, `FIW 4344` |
| `BIOL 2804H` | `BIOL 4004`, `BIOL 4564` |
| `BIOL 4774` | `BCHM 4784` |
| `BIOL 5064` | `ALS 5094` |
| `BIT 4614` | `BIT 4624`, `BIT 4644`, `BIT 4654` |
| `BMVS 4064` | `BMVS 5224` |
| `BSE 3305` | `BSE 5244`, `CEE 5244` |
| `CEE 2824` | `CEE 3274` |
| `CHE 3184` | `CHE 4015`, `CHE 4016`, `CHE 4024`, `CHE 4185`, `CHE 5094` |
| `CHEM 1036H` | `ALS 3204` |
| `CHEM 1055H` | `CHEM 1036`, `CHEM 1056`, `GEOS 4614` |
| `CHEM 1056H` | `BIOL 2604`, `BIOL 2614`, `CHEM 2114`, `CHEM 2154`, `CHEM 2424`, `CHEM 2514` (+4 more) |
| `CHEM 2565H` | `CHEM 2536` |
| `CHEM 3114` | `BCHM 4124` |
| `CHEM 3124` | `BCHM 4124` |
| `CHEM 3615H` | `CHEM 3625` |
| `CHEM 3616H` | `CHEM 3626`, `CHEM 4404` |
| `CHEM 36616` | `CHEM 5124` |
| `COMM 2034` | `CMST 3024`, `JMC 3114`, `JMC 3154`, `JMC 3284`, `JMC 3314`, `JMC 3344` (+1 more) |
| `COMM 2044` | `PR 3014`, `PR 3334`, `PR 4414` |
| `COMM 3014` | `PR 4304` |
| `COMM 3144` | `PR 4304` |
| `COMM 3154` | `JMC 3174`, `JMC 4094`, `JMC 4274` |
| `COS 2164` | `BIOL 2124` |
| `CS 1124` | `CS 3414`, `MATH 3414`, `ME 4654` |
| `CS 1705` | `CS 3414`, `MATH 3414` |
| `CS 2604` | `BIT 5564` |
| `CS 2704` | `CS 5774` |
| `CS 5104` | `CS 6104` |
| `CS 5525` | `STAT 5234` |
| `CS 5824` | `CS 5814`, `ECE 6514`, `ECE 6524` |
| `CSES 3134` | `CSES 4064`, `CSES 4134`, `CSES 4214`, `CSES 4854`, `ENSC 4774`, `FREC 4374` |
| `CSES 4314` | `ENSC 4414` |
| `ECE 1574` | `ISE 2034`, `MATH 2534`, `ME 4654` |
| `ECE 2014` | `ECE 4534` |
| `ECE 2074` | `ECE 2274` |
| `ECE 2500` | `CS 4504` |
| `ECE 2504` | `AOE 4414` |
| `ECE 2534` | `CS 3274`, `ECE 4534` |
| `ECE 4214` | `ECE 5200`, `MSE 5200` |
| `ECE 4405` | `AOE 5744`, `ECE 5744`, `ISE 5744`, `ME 5544` |
| `ECE 5424G` | `ECE 6524` |
| `ECE 5604` | `ECE 5634` |
| `ECE 5655` | `ECE 6604` |
| `ECON 2115` | `ECON 5945` |
| `ECON 2116` | `ECON 5945` |
| `ECON 2125` | `ECON 5945` |
| `ECON 2126` | `ECON 5945` |
| `ECON 2894` | `PPE 4884` |
| `ECPE 4505` | `ECE 5505` |
| `EDCI 4604` | `EDCO 5264` |
| `EDCI 5004` | `EDCI 6505` |
| `EDCI 5605` | `EDCI 5606` |
| `EDCI 6034` | `EDCI 6534` |
| `EDRE 5404` | `EDCO 5264` |
| `ENGL 1204H` | `ADV 2034`, `AFST 2644`, `CMST 2034`, `COMM 2024`, `COMM 2124`, `ENGL 2034` (+37 more) |
| `ENGL 3104` | `ENGL 4874` |
| `ENGL H1204` | `ENGL 2804`, `NDIG 2804` |
| `ENGR 2164` | `BIOL 2124` |
| `ENGR 5004` | `ENGR 5204` |
| `ENGR 5104` | `ENGR 5204` |
| `ENSC 3114` | `CHEM 4734`, `CSES 4064`, `CSES 4134`, `CSES 4854`, `ENSC 4734`, `ENSC 4774` (+1 more) |
| `ENSC 3124` | `CHEM 4734`, `CSES 4134`, `CSES 4854`, `ENSC 4734` |
| `ESM 2074` | `AOE 4024`, `AOE 4404`, `AOE 4414`, `BMES 3154`, `BMES 3184`, `BMES 4034` (+9 more) |
| `ESM 3015` | `ESM 5014` |
| `ESM 3016` | `ESM 4014` |
| `ESM 5324` | `ESM 6324` |
| `ESM 5464` | `CEE 6464`, `ESM 6464` |
| `ESM 5504` | `ESM 6504`, `ESM 6544` |
| `ESM 5514` | `ESM 6544` |
| `FIW 4514` | `BMVS 5764` |
| `FOR 2004` | `FREC 3754`, `WATR 3754` |
| `FOR 2114` | `FREC 3754`, `WATR 3754` |
| `FOR 2214` | `FREC 3224`, `FREC 3314`, `FREC 3714`, `FREC 3724`, `FREC 4114` |
| `FOR 2314` | `BIOL 4334`, `FREC 3314`, `NR 4105` |
| `FOR 2414` | `FREC 3224` |
| `FOR 2514` | `FREC 4414` |
| `FOR 3314` | `FREC 3324`, `FREC 3754`, `WATR 3754` |
| `FOR 3324` | `FREC 4364`, `FREC 4514` |
| `FOR 5254` | `FREC 6214`, `GEOG 6214` |
| `FOR 5264` | `FREC 6214`, `GEOG 6214` |
| `FREC 3004` | `FREC 4044` |
| `FREC 3215` | `FREC 5224` |
| `FREC 3216` | `FREC 5224` |
| `FREC 3414` | `FREC 5416` |
| `FREC 4424` | `FREC 5416` |
| `FREC 5264` | `FREC 6214`, `GEOG 6214` |
| `FST 4514` | `FST 5664` |
| `FST 4604` | `FST 5604` |
| `GBCB 5314` | `CS 5854` |
| `GEOG 5354` | `GEOG 5374G` |
| `GEOS 3114` | `CEE 4144` |
| `GER 3104` | `GER 3204` |
| `GIA 5034` | `PSCI 6214` |
| `GIA 5164` | `PSCI 6214` |
| `GIA 5264` | `PSCI 6204` |
| `GIA 5444` | `PSCI 5464` |
| `GIA 5474` | `PSCI 6004` |
| `GIA 5704` | `PSCI 6164` |
| `GIA 5714` | `PSCI 6174` |
| `GIA 5734` | `PSCI 6154` |
| `GIA 5744` | `PSCI 6184` |
| `GRAD 5104` | `PSCI 6004`, `PSCI 6254` |
| `HD 2335` | `HD 2434`, `HD 3434`, `HD 4964` |
| `HD 2336` | `HD 3434`, `HD 4964` |
| `HIST 2004` | `HIST 4004` |
| `HIST 3904` | `HIST 4914` |
| `HNFE 2224` | `HNFE 3224` |
| `HNFE 4025` | `HNFE 4704`, `HNFE 4804` |
| `HNFE 4026` | `HNFE 4024`, `HNFE 4125`, `HNFE 4624` |
| `HNFE 5104` | `HNFE 5144` |
| `HTM 4534` | `HTM 5534` |
| `HTM 5544` | `HTM 6464` |
| `IS 1024H` | `IS 3514`, `IS 3524`, `IS 3554`, `IS 3574`, `IS 3584`, `IS 3625` (+16 more) |
| `IS 1114` | `IS 2114`, `PSCI 2114` |
| `ITDS 2114` | `ITDS 2224` |
| `LDRS 1015` | `ALCE 3014`, `LDRS 3104`, `LDRS 3304`, `LDRS 4044` |
| `MATH 1114` | `CS 3744`, `ESM 4124`, `ISE 2404`, `MATH 2214H`, `STAT 4584` |
| `MATH 1206` | `BSE 2304`, `CEE 3104` |
| `MATH 1206H` | `CEE 3104` |
| `MATH 1224` | `CS 3744` |
| `MATH 1525` | `SBIO 2504` |
| `MATH 1526` | `AAEC 5026` |
| `MATH 2015` | `BIOL 5034`, `ENSC 4414` |
| `MATH 2016` | `CEE 3104`, `FREC 5374` |
| `MATH 2024` | `CEE 3104` |
| `MATH 2224` | `AOE 4024`, `AOE 4084`, `AOE 4264`, `ESM 4084`, `ESM 4124`, `ESM 4734` (+8 more) |
| `MATH 2224H` | `AOE 4024`, `ESM 4734`, `ME 3404`, `STAT 3704`, `STAT 4364`, `STAT 4444` |
| `MATH 2514` | `ESM 5754`, `MATH 5754` |
| `MATH 4525` | `MATH 5484`, `MATH 5545`, `MATH 5546`, `STAT 6105` |
| `MATH 4526` | `STAT 5104` |
| `MATH 4544` | `ESM 5754`, `MATH 5754` |
| `MATH 4584` | `STAT 5044` |
| `ME 2124` | `ME 3404` |
| `ME 3134` | `AOE 3044` |
| `ME 3514` | `ME 3504`, `ME 4504` |
| `ME 4304` | `ECE 5210` |
| `ME 4404` | `ECE 5210` |
| `ME 5744` | `ME 6744` |
| `ME 6754` | `BMES 6174` |
| `MINE 3534` | `MINE 3544` |
| `MSCI 2406` | `ECON 4434` |
| `MSE 3094` | `ESM 3054`, `MSE 2014`, `MSE 3054` |
| `MSE 4254` | `ECE 5210` |
| `MSE 4354` | `ECE 5210` |
| `MSE 4564` | `MSE 5504` |
| `MUS 2744` | `MUS 4744` |
| `NR 1115` | `FREC 3774`, `GEOG 1116` |
| `NR 2554` | `FREC 3774` |
| `PAPA 5034` | `PSCI 6214` |
| `PHIL 2894` | `PPE 4884` |
| `PHIL 5334` | `PHIL 6324` |
| `PHIL 5344` | `PHIL 6324` |
| `PHYS 3455` | `ECE 5200`, `MSE 5200` |
| `PPWS 3104` | `PPWS 5204`, `PPWS 5214` |
| `PPWS 5064` | `ALS 5094` |
| `PSCI 1114` | `IS 2114`, `PSCI 2114` |
| `PSCI 2894` | `PPE 4884` |
| `PSCI 3264` | `PSCI 4214` |
| `PSYC 2004` | `ENGL 4134`, `PSYC 1094`, `PSYC 2054`, `PSYC 3034`, `PSYC 3054`, `PSYC 4134` (+2 more) |
| `PSYC 2094` | `PSYC 3094`, `PSYC 4294` |
| `PSYC 5115` | `PSYC 6924` |
| `PSYC 5124` | `PSYC 6934` |
| `PSYC 5125` | `PSYC 6934` |
| `PSYC 5126` | `PSYC 6934` |
| `PSYC 5534` | `PSYC 5544`, `PSYC 5554` |
| `RED 1624` | `RED 3624` |
| `RED 2604` | `RED 2624` |
| `REL 2414` | `JUD 3404` |
| `RLCL 3144` | `ENGL 4084` |
| `SOC 2044` | `PSVP 4104` |
| `SOC 3024` | `PSYC 2124` |
| `SOC 3414` | `CRIM 4424`, `CRIM 4454`, `CRIM 4474`, `PSVP 4444`, `SOC 4444` |
| `STAT 2405` | `PSYC 4294` |
| `STAT 4524` | `SOC 6204` |
| `STAT 5004` | `ISE 5114` |
| `STAT 5304` | `AAEC 6564`, `ECON 6564`, `STAT 6544` |
| `STAT 5634` | `STAT 6634` |
| `STAT 5654` | `PSCI 5116` |
| `STAT 5665` | `PSYC 6924`, `PSYC 6934` |
| `STAT 5666` | `PSYC 6924`, `PSYC 6934` |
| `TA 2054` | `CINE 3524` |
| `UAP 5104` | `UAP 5774` |
| `UAP 5144` | `UAP 5804` |
| `UAP 5164` | `PSCI 6214` |
| `UAP 5264` | `PSCI 6204` |
| `UH 4095H` | `MSE 4096H` |
| `VM 8224` | `PHS 5944` |
| `VM 8364` | `BMVS 5764`, `PHS 5944` |
| `VM 8464` | `PHS 5944` |
| `VM 8504` | `PHS 5944` |
| `VM 8664` | `PHS 5944` |
| `WGS 5114` | `PSCI 5384`, `WGS 5424` |

## 5. Requirement blocks the parser refused to guess at

The build spec says to ask rather than pick when a program page is ambiguous about whether a block is 'one of' or 'all of'. These 44 blocks are stored with `courses_required = UNVERIFIED` rather than a guess.

- [ ] BIOLOGICAL-SCIENCES-BS-BIOLOGY-EDUCATION: cannot tell how many courses or credits 'Select at least two linked or inclusive laboratory courses of the following:' requires (group: Elective Courses > a. Linked or Inclusive Laboratory Courses).
- [ ] BIOLOGICAL-SCIENCES-BS: cannot tell how many courses or credits 'a. Select at least one of the following:' requires (group: Elective Courses).
- [ ] BIOLOGICAL-SCIENCES-BS: cannot tell how many courses or credits 'b. Select at least three linked or inclusive laboratory courses from the list below (two must be BIOL or cross listed courses). Note: courses used to complete this requirement also count as Biological Sciences elective credits (section c).' requires (group: Elective Courses).
- [ ] BIOLOGICAL-SCIENCES-BS: cannot tell how many courses or credits 'c. Select at least 12 credits at the 3000 or 4000 level from the following list of Biological Sciences elective credits. A maximum of 9 credits of non-BIOL or non-cross listed courses from the list below may be counted toward the 22 required Biological Sciences elective credits.' requires (group: Elective Courses > Inclusive Lab Courses).
- [ ] ECONOMICS-BA-POLICY-REGULATION: cannot tell how many courses or credits 'Select number of Free Electives sufficient to achieve 120 total credit hours' requires (group: Free Electives).
- [ ] GEOSCIENCES-BS-EARTH-SCIENCE-SOCIETY: cannot tell how many courses or credits 'Complete remaining credit hours needed to satisfy 120 credit hour degree requirement. Credit hours will depend on options of courses chosen in the major and option requirements.' requires (group: Free Electives).
- [ ] GEOSCIENCES-BS-GEOBIOLOGY-PALEOBIOLOGY: cannot tell how many courses or credits 'Complete remaining credit hours needed to satisfy degree 120 credit hour requirement (Students may need to complete less credit hours in this category depending on choices in categories above)' requires (group: Free Electives).
- [ ] NANOSCIENCE-BS: cannot tell how many courses or credits 'Select four classes from the lists below to reach at least 15 credit hours total for Electives. You can select from within or across themes.' requires (group: Elective Courses).
- [ ] STATISTICAL-DATA-SCIENCE: cannot tell how many courses or credits '*All students completing a B.S. in Statistics must complete STAT 3005 Statistical Methods and MATH 1225 - MATH 1226 . This requirement is included in Pathways Concept 5.' requires (group: Major Requirements).
- [ ] STATISTICAL-METHODS-THEORY: cannot tell how many courses or credits 'All students completing a B.S. in Statistics must complete STAT 3005 Statistical Methods. This requirement is included in Pathways Concept 5.' requires (group: Degree Core Requirements).
- [ ] STATISTICAL-METHODS-THEORY: cannot tell how many courses or credits 'All students completing a B.S. in Statistics must complete MATH 1225 - MATH 1226 . These courses are included in Pathways Concept 5.' requires (group: Major Requirements).
- [ ] ELEMENTARY-EDUCATION-PK-6-BS: cannot tell how many courses or credits 'Option Required Courses - Select two introductory science courses from two different content areas including BIOL, CHEM, ENSC, GEOS, ISC, or PHYS; you must complete two courses from different content areas. Ex: BIOL XXXX + GEOS XXXX' requires (group: Pathways to General Education > Pathways Concept 4 - Reasoning in the Natural Sciences).
- [ ] TECHNOLOGY-EDUCATION: cannot tell how many courses or credits 'Choose from approved list' requires (group: Ungrouped).
- [ ] TECHNOLOGY-EDUCATION: cannot tell how many courses or credits 'Choose from approved list' requires (group: Ungrouped).
- [ ] TECHNICAL-SCIENTIFIC-COMMUNICATION-BA: cannot tell how many courses or credits 'II. Select two of the following:' requires (group: Major Requirements > Technical and Scientific Communication Electives).
- [ ] TECHNICAL-SCIENTIFIC-COMMUNICATION-BA: cannot tell how many courses or credits 'III. Select two of the following:' requires (group: Major Requirements > Technical and Scientific Communication Electives).
- [ ] HISTORY-BA-UNDERGRADUATE-RESEARCH-THESIS: cannot tell how many courses or credits 'Any 2000, 3000, or 4000-level HIST course not used to complete History degree core or major requirements' requires (group: Option Required Courses > Option B - Semester-long project building on work completed in HIST 4914).
- [ ] PHILOSOPHY-POLITICS-ECONOMICS-BA: cannot tell how many courses or credits '2. From the five Focus Area courses, choose at least (i) two courses from PSCI (ii) two courses from ECON, and (iii) three courses at the 3000-4000 levels.' requires (group: Major Requirements > B. Focus Area).
- [ ] PHILOSOPHY-POLITICS-ECONOMICS-BA: cannot tell how many courses or credits '4. Students are strongly encouraged to take PPE 3900 , a zero-credit Bridge Learning Experience course, as part of their degree. This course can be paired with PPE 4964 : Field Work/Practicum, allowing students to gain experiential learning credit as part of their Focus Area.' requires (group: Major Requirements > B. Focus Area).
- [ ] CRIMINOLOGY-BS: cannot tell how many courses or credits 'Take in the order listed' requires (group: Degree Core Requirements > Sociology).
- [ ] CRIMINOLOGY-BS: cannot tell how many courses or credits 'Take in order listed' requires (group: Major Requirements).
- [ ] SOCIOLOGY-BS: cannot tell how many courses or credits 'Take in the order listed' requires (group: Degree Core Requirements > Sociology).
- [ ] SOCIOLOGY-BS: cannot tell how many courses or credits '1000-2000 level: Must take 6 credits with 6 credits maximum.' requires (group: Sociology Elective Courses).
- [ ] SOCIOLOGY-BS: cannot tell how many courses or credits '3000 level: 3 credits required; may take 3 credits of 4000 level instead. Maximum of 3 credits.' requires (group: Sociology Elective Courses).
- [ ] MINOR-ACTUARIAL-SCIENCE: cannot tell how many courses or credits 'Complete Courses from three areas of study.' requires (group: Required Minor Courses).
- [ ] MINOR-ARTIFICIAL-INTELLIGENCE: cannot tell how many courses or credits 'Students complete the following sequence, which builds programming skills, computational reasoning, and foundational AI knowledge.' requires (group: I. Core Technical Foundations (9 credits)).
- [ ] MINOR-COMMUNITY-ENGAGEMENT-AND-SERVICE: cannot tell how many courses or credits 'Community Topics (select 3-6 credits):' requires (group: Elective Courses > Select 3-6 credits from each of the 3 categories below for a total of 12 credits.).
- [ ] MINOR-COMMUNITY-ENGAGEMENT-AND-SERVICE: cannot tell how many courses or credits 'Community Methods (select 3-6 credits):' requires (group: Elective Courses > Select 3-6 credits from each of the 3 categories below for a total of 12 credits.).
- [ ] MINOR-COMMUNITY-ENGAGEMENT-AND-SERVICE: cannot tell how many courses or credits 'Community Experiences (select 3-6 credits):' requires (group: Elective Courses > Select 3-6 credits from each of the 3 categories below for a total of 12 credits.).
- [ ] MINOR-CROP-SOIL-ENVIRONMENTAL-SCIENCES: cannot tell how many courses or credits 'Can select 1-3 credit hours from the following courses:' requires (group: Restricted Electives).
- [ ] MINOR-ENVIRONMENTAL-SCIENCE: cannot tell how many courses or credits 'Select minimum: 9 credits of the following, 6 or more from courses beginning with CSES/ENSC)' requires (group: Restricted Electives).
- [ ] MINOR-ENVIRONMENTAL-SCIENCE: cannot tell how many courses or credits 'Can select 1-3 Credit Hours from the following courses:' requires (group: Restricted Electives).
- [ ] MINOR-FOOD-AGRICULTURE-SOCIETY: cannot tell how many courses or credits 'Choose at least 6 (and up to 12) credit hours of courses from the list below, with at least one course at the 3000/4000 level. One of your chosen courses must be Pathways.' requires (group: Integrative Courses (6 Credit Hours)).
- [ ] MINOR-FOOD-AGRICULTURE-SOCIETY: cannot tell how many courses or credits 'You may choose 6 credit hours from either the list Integrative Courses above, or from the list below (for a total of 12 credit hours between the two lists).' requires (group: Free Electives (6 Credit Hours)).
- [ ] MINOR-HORTICULTURE: cannot tell how many courses or credits 'Can select 1-3 credit hours from the following courses:' requires (group: Restricted Electives).
- [ ] MINOR-HOUSING-SOCIETY: cannot tell how many courses or credits 'Must choose at least one Pathways course' requires (group: II. Mid-Level Experience Elective Courses > Family and Community Track).
- [ ] MINOR-LANDSCAPE-ARCHITECTURE: cannot tell how many courses or credits 'Complete the following:' requires (group: Required Minor Courses).
- [ ] MINOR-NATURAL-RESOURCES-RECREATION: cannot tell how many courses or credits 'Complete all courses below (9 credits)' requires (group: Required Minor Courses).
- [ ] MINOR-PLANT-HEALTH-SCIENCES: cannot tell how many courses or credits 'Can select 1-3 credit hours from the following courses:' requires (group: Elective Courses).
- [ ] MINOR-TURFGRASS-MANAGEMENT: cannot tell how many courses or credits 'Complete the following 9 credits:' requires (group: Required Minor Courses).
- [ ] MINOR-TURFGRASS-MANAGEMENT: cannot tell how many courses or credits 'Can select 1-3 credit hours from the following courses:' requires (group: Restricted Electives).
- [ ] MINOR-URBAN-COMMUNITY-FORESTRY: cannot tell how many courses or credits 'Complete the following:' requires (group: Required Minor Courses).
- [ ] MINOR-VITICULTURE: cannot tell how many courses or credits 'Can select 1-3 credit hours from the following courses:' requires (group: Restricted Electives).
- [ ] MINOR-WETLAND-SCIENCE: cannot tell how many courses or credits 'Can select 1-3 Credit Hours from the following courses:' requires (group: Required Electives (Choose 3)).

## 6. Prerequisites stored as raw text only

56 prerequisite strings mix AND and OR at one level with no parentheses, so precedence would have been a guess. `prereq_logic` reads `UNPARSED` and `prereq_raw` carries the catalog's exact words. Only the ones on a plausible path need resolving:

- [ ] `AAEC 4504` -- AAEC 3004 and STAT 3005 or STAT 3615 or BIT 2405
- [ ] `ALS 2404` -- (BIOL 1015 and BIOL 1016) or ( BIOL 1105 and BIOL 1106 ) or (BIOL 1205H and BIOL 1206H) and ( CHEM 1015 and CHEM 1016 )
- [ ] `ALS 4574` -- ALS 3104 or BIOL 2004 and BIOL 1106
- [ ] `AOE 2024` -- ( ESM 2104 and ESM 2204 ) or AOE 2014 and ( MATH 2204 or MATH 2204H or MATH 2406H )
- [ ] `AOE 4234` -- AOE 3114 and ( AOE 3164 or AOE 3264 ) or ME 3414 and ME 2134
- [ ] `BC 3014` -- PHYS 2205 and PHYS 2215 or PHYS 2305
- [ ] `BC 3064` -- ( BC 2064 or CEM 2104 ) and ( PHYS 2205 and PHYS 2215 or PHYS 2305 )
- [ ] `BC 3114` -- BC 2024 and ( PHYS 2305 or PHYS 2205 and PHYS 2215 ) or ( CEM 2104 and PHYS 2305 )
- [ ] `BCHM 4124` -- BCHM 4115 and ( CHEM 2114 and CHEM 2124 ) or (CHEM 3114 and CHEM 3124)
- [ ] `BIOL 2004` -- ( BIOL 1105 or ISC 2105 ) and BIOL 1106 and ( CHEM 1036 or CHEM 1056 or CHEM 2565 or ISC 2105 ) or ( CHEM 1015 and CHEM 1016 )
- [ ] `BIOL 2404` -- (BIOL 1005 and BIOL 1006) or ( BIOL 1105 and BIOL 1106 ) or (BIOL 1205H and BIOL 1206H) and CHEM 1015 and CHEM 1016
- [ ] `BIOL 3254` -- (BIOL 1005 and BIOL 1006) or ( BIOL 1105 or (BIOL 1205H and BIOL 1206H)
- [ ] `BIOL 4354` -- (BIOL 1005 and BIOL 1006) and (BIOL 1015 and BIOL 1016) or ( BIOL 1105 and BIOL 1106 and BIOL 1115 and BIOL 1116 )
- [ ] `BIOL 4574` -- BIOL 1106 and ALS 3104 or BIOL 2004
- [ ] `BMES 5304` -- CHE 3114 and ( CHE 3044 or CHE 3144 or ( ME 3304 and ME 3404
- [ ] `BSE 5244` -- BSE 4344 or CEE 5204 or GEOG 4084 and BSE 3305 or CEE 4304
- [ ] `CEE 5244` -- BSE 4344 or CEE 5204 or GEOG 4084 and BSE 3305 or CEE 4304
- [ ] `CHE 5304` -- ( CHE 3114 and ( CHE 3044 or CHE 3144 or ( ME 3304 and ME 3404
- [ ] `CHEM 4615` -- ISC 2106H or ( CHEM 1036 or CHEM 1056 or CHEM 1056H) and ( MATH 1026 or MATH 1226 )
- [ ] `CHEM 4616` -- ISC 2106H or ( CHEM 1036 or CHEM 1056 or CHEM 1056H) and ( MATH 1026 or MATH 1226 ) and ( PHYS 2206 or PHYS 2306 )
- [ ] `CHEM 4734` -- CSES 3114 or ENSC 3114 or GEOS 3614 and CSES 3124 or ENSC 3124 or GEOS 3624 and CHEM 2514 or CHEM 2535 and CHEM 2114 and ( MATH 1026 or MATH 1226 )
- [ ] `CS 3414` -- ( CS 1044 or CS 1705 or CS 1114 or CS 1124) and MATH 2406H or ( CMDA 2005 and CMDA 2006 ) or ( MATH 2214 or MATH 2214H ) and ( MATH 2204H or MATH 2204 )
- [ ] `CS 4664` -- CS 3114 and CS 3654 or CMDA 3654 or STAT 3654
- [ ] `CS 5854` -- CS 4104 or CS 5046 and GBCB 5314
- [ ] `CSES 4064` -- BIOL 1105 and ( CSES 3114 or ENSC 3114 or GEOS 3614 ) or (CSES 3134 or ENSC 3134 )
- [ ] `EDCO 5264` -- EDCO 5204 and ( EDRE 5404 or EDCI 4604) or EDCO 5204 and ( EDRE 5404 or EDCI 4604)
- [ ] `ENSC 4314` -- MATH 1026 or MATH 1226 and ( BIOL 1105 or BIOL 1106 ) and ( CHEM 1035 or CHEM 1036 )
- [ ] `ENSC 4414` -- ( ENSC 3604 or ENSC 4314 or CSES 4314 or BIOL 4004 ) and ( MATH 1026 or MATH 2015 and CHEM 1036 and BIOL 1105 )
- [ ] `ENSC 4734` -- CSES 3114 or ENSC 3114 or GEOS 3614 and CSES 3124 or ENSC 3124 or GEOS 3624 and CHEM 2514 or CHEM 2535 and CHEM 2114 and ( MATH 1026 or MATH 1226 )
- [ ] `ENT 4354` -- (BIOL 1005 and BIOL 1006) and (BIOL 1015 and BIOL 1016) or ( BIOL 1105 and BIOL 1106 and BIOL 1115 and BIOL 1116 )
- [ ] `FIN 4255` -- FIN 3254 and FIN 4254 or FIN 4244
- [ ] `FST 5014` -- STAT 2004 or FST 4524 )
- [ ] `GEOS 4154` -- MATH 2204 or MATH 2204H and MATH 2214 and PHYS 2305 and GEOS 3104
- [ ] `GEOS 4174` -- MATH 2204 or MATH 2204H and MATH 2214 and PHYS 2305 and GEOS 3104
- [ ] `GEOS 4634` -- ( MATH 1225 or MATH 1025 ) and ( CHEM 1035 or CHEM 1055 ) or ( ISC 1106 and ISC 1116 )
- [ ] `HD 2434` -- HD 1004 and HD 1434 or HD 2335
- [ ] `HNFE 4004` -- COMM 2004 or ALCE 3634 and HNFE 2484
- [ ] `HNFE 4224` -- (BIOL 1005 or BIOL 1105 or BIOL 1205H) and (BIOL 1006 or BIOL 1106 or BIOL 1206H) and ( CHEM 1036 or CHEM 1056 ) or ISC 2106 and HNFE 2484
- [ ] `HNFE 4774` -- HNFE 2014 or HNFE 2014H and HNFE 2484
- [ ] `MATH 3414` -- ( CS 1044 or CS 1705 or CS 1114 or CS 1124) and MATH 2406H or ( CMDA 2005 and CMDA 2006 ) or ( MATH 2214 or MATH 2214H ) and ( MATH 2204 or MATH 2204H )
- [ ] `MATH 4425` -- MATH 2406H or CMDA 2006 or MATH 2214 or MATH 2214H and MATH 3224
- [ ] `MATH 4445` -- MATH 2406H or ( CMDA 2005 and CMDA 2006 ) or ( MATH 2214 or MATH 2214H ) and ( MATH 2204 or MATH 2204H )
- [ ] `MATH 4446` -- MATH 2406H or ( CMDA 2005 and CMDA 2006 ) or ( MATH 2214 or MATH 2214H ) and ( MATH 2204 or MATH 2204H )
- [ ] `ME 4234` -- AOE 3114 and ( AOE 3164 or AOE 3264 ) or ME 3414 and ME 2134
- [ ] `MGT 4084` -- MGT 3304 or MGT 3404 and MGT 3614
- [ ] `MGT 4344` -- MGT 3304 or MGT 3404 and MGT 3324 and MGT 3604 and BIT 3414
- [ ] `NANO 2314` -- ( MATH 1026 or MATH 1226 ) and ( CHEM 1035 or CHEM 1055 ) and ( PHYS 2205 or PHYS 2305 ) or ISC 1106
- [ ] `PHYS 4574` -- PHYS 2205 and PHYS 2206 or PHYS 2305 and PHYS 2306
- [ ] `PSCI 5374` -- PSCI 5214 and PSCI 5554 or UAP 5564
- [ ] `PSYC 3094` -- ( PSYC 1094 or PSYC 2094) or STAT 3604 or STAT 3615 )
- [ ] `PSYC 6924` -- PSYC 5114 or PSYC 5115 and ( STAT 5605 and STAT 5606 ) or ( STAT 5615 and STAT 5616 ) or (STAT 5665 and STAT 5666)
- [ ] `PSYC 6934` -- PSYC 5124 or PSYC 5125 or PSYC 5126 and ( STAT 5605 and STAT 5606 ) or ( STAT 5615 and STAT 5616 ) or (STAT 5665 and STAT 5666)
- [ ] `SOC 4114` -- SOC 1004 and SOC 1014 or AFST 1714
- [ ] `STAT 4444` -- (MATH 2224 or MATH 2224H or MATH 2204 or MATH 2204H or MATH 2406H or CMDA 2005 ) and ( STAT 3104 or STAT 4105 or STAT 4705 or CMDA 2006 ) and STAT 3006 or STAT 3616 or STAT 4706
- [ ] `STAT 5044` -- STAT 5615 and STAT 4584 or MATH 4584
- [ ] `WATR 3754` -- ( BIOL 1106 or BIOL 1006) and CHEM 1035 and FREC 2004 or (FOR 2004 or FREC 2114 or FOR 2114 or FREC 3314 or FOR 3314 or BIOL 2804 or ENSC 3604 )

