# Record 1

Check all 43 meal labels against glucose readings and activity on the same timeline.

`physionet/cgmacros@1.0.0`

```text
Start time: not set
meal_type (at 13980 s): Lunch
meal_type (at 37080 s): Dinner
meal_type (at 49500 s): Snacks
meal_type (at 78480 s): Breakfast
meal_type (at 91800 s): Lunch
meal_type (at 108420 s): Snacks
meal_type (at 120120 s): Dinner
meal_type (at 135180 s): Snacks
meal_type (at 167820 s): Breakfast
meal_type (at 188460 s): Lunch
meal_type (at 207120 s): Dinner
meal_type (at 209880 s): Snacks
meal_type (at 215760 s): Snacks
meal_type (at 254820 s): Breakfast
meal_type (at 268140 s): Lunch
meal_type (at 284160 s): Snacks
meal_type (at 292320 s): Dinner
meal_type (at 299820 s): Snacks
meal_type (at 341520 s): Breakfast
meal_type (at 355560 s): Lunch
meal_type (at 383700 s): Dinner
meal_type (at 384480 s): Dinner
meal_type (at 426240 s): Breakfast
meal_type (at 438900 s): Lunch
meal_type (at 465960 s): Dinner
meal_type (at 469680 s): Dinner
meal_type (at 517020 s): Breakfast
meal_type (at 531720 s): Lunch
meal_type (at 551160 s): Dinner
meal_type (at 559200 s): Snacks
meal_type (at 602880 s): Breakfast
meal_type (at 615360 s): Lunch
meal_type (at 639960 s): Dinner
meal_type (at 640320 s): Dinner
meal_type (at 647940 s): Snacks
meal_type (at 687900 s): Breakfast
meal_type (at 702960 s): Lunch
meal_type (at 719760 s): Dinner
meal_type (at 720660 s): Dinner
meal_type (at 773820 s): Breakfast
meal_type (at 785820 s): Lunch
meal_type (at 811740 s): Dinner
meal_type (at 865680 s): Breakfast
Source: sensors
```

<!-- signal: Calories (Activity), 0-883800 s, 14730 values -->
![Calories (Activity)](signal-1.svg)

```text
  Channel Calories (Activity): Calories (Activity), unit kcal, 0.0166667 Hz, 0-883800 s.
```

<!-- signal: Dexcom GL, 0-883800 s, 14730 values -->
![Dexcom GL](signal-2.svg)

```text
  Channel Dexcom GL: Dexcom GL, unit mg/dl, 0.0166667 Hz, 0-883800 s.
```

<!-- signal: HR, 0-883800 s, 14730 values -->
![HR](signal-3-HR.svg)

```text
  Channel HR: HR, unit bpm, 0.0166667 Hz, 0-883800 s.
```

<!-- signal: Libre GL, 0-883800 s, 14730 values -->
![Libre GL](signal-4.svg)

```text
  Channel Libre GL: Libre GL, unit mg/dl, 0.0166667 Hz, 0-883800 s.
```

<!-- signal: METs, 0-883800 s, 14730 values -->
![METs](signal-5-METs.svg)

```text
  Channel METs: METs, 0.0166667 Hz, 0-883800 s.
```

## Metadata

```text
Record:
{'meals': [{'Amount Consumed': 100.0,
            'Calories': 1170.0,
            'Carbs': 85.0,
            'Fat': 54.2,
            'Fiber': 12.0,
            'Image path': 'photos/00000005-PHOTO-2020-5-1-14-23-0.jpg',
            'Meal Type': 'Lunch',
            'Protein': 88.0,
            'Sugar': None,
            'Timestamp': '2020-05-01 14:23:00'},
           {'Amount Consumed': 100.0,
            'Calories': 80.0,
            'Carbs': 18.0,
            'Fat': 0.0,
            'Fiber': 0.0,
            'Image path': 'photos/00000007-PHOTO-2020-5-1-20-48-0.jpg',
            'Meal Type': 'Dinner',
            'Protein': 0.0,
            'Sugar': None,
            'Timestamp': '2020-05-01 20:48:00'},
           {'Amount Consumed': 100.0,
            'Calories': 110.0,
            'Carbs': 24.0,
            'Fat': 2.0,
            'Fiber': 0.0,
            'Image path': None,
            'Meal Type': 'Snacks',
            'Protein': 0.0,
            'Sugar': None,
            'Timestamp': '2020-05-02 00:15:00'},
           '… 40 more'],
 'recording_start_local': '2020-05-01 10:30:00',
 'source_record_id': 'cgmacros-CGMacros-001',
 'source_subject_id': 'CGMacros-001',
 'subject_id': 'CGMacros-001',
 'supplementary': {'bio': {'columns': ['Age', 'Gender', 'BMI', 'Body weight ', 'Height ',
                                       'Self-identify ', 'A1c PDL (Lab)', 'Fasting GLU - PDL (Lab)',
                                       'Insulin ', 'Triglycerides', 'Cholesterol', 'HDL',
                                       'Non HDL ', 'LDL (Cal)', 'VLDL (Cal)', 'Cho/HDL Ratio',
                                       'Collection time PDL (Lab)', '#1 Contour Fingerstick GLU',
                                       'Time (t)', ' #2 Contour Fingerstick GLU', 'Time (t)',
                                       '#3 Contour Fingerstick GLU', 'Time (t)'],
                           'values': ['27', 'M', '22.26523858', '133.8', '65', 'Hispanic/Latino',
                                      '5.4', '91', '2.5', '67', '216', '74', '142', '130', '13',
                                      '2.9', '11:06:00 AM', '89', '9:40', '73', '12:11', '81',
                                      '13:18']},
                   'gut_health_test': {'columns': ['Gut Lining Health', 'LPS Biosynthesis Pathways',
                                                   'Biofilm, Chemotaxis, and Virulence Pathways',
                                                   'TMA Production Pathways',
                                                   'Ammonia Production Pathways',
                                                   'Metabolic Fitness',
                                                   'Active Microbial Diversity',
                                                   'Butyrate Production Pathways',
                                                   'Flagellar Assembly Pathways',
                                                   'Putrescine Production Pathways',
                                                   'Uric Acid Production Pathways',
                                                   'Bile Acid Metabolism Pathways',
                                                   'Inflammatory Activity', 'Gut Microbiome Health',
                                                   'Digestive Efficiency', 'Protein Fermentation',
                                                   'Gas Production',
                                                   'Methane Gas Production Pathways',
                                                   'Sulfide Gas Production Pathways',
                                                   'Oxalate Metabolism Pathways',
                                                   'Salt Stress Pathways',
                                                   'Microbiome-Induced Stress'],
                                       'values': ['2', '2', '1', '2', '1', '3', '2', '3', '2', '2',
                                                  '2', '3', '2', '3', '1', '1', '2', '3', '1', '1',
                                                  '3', '2']},
                   'microbes': {'columns': ['Abiotrophia defectiva ', 'Abiotrophia sp. HMSC24B09 ',
                                            'Acetivibrio ethanolgignens ',
                                            'Acetivibrio ethanolgignens strain ACET-33324 ',
                                            'Achromobacter ', 'Acidaminococcus intestini RyC-MR95 ',
                                            'Acidaminococcus sp. BV3L6 ',
                                            'Acidaminococcus sp. D21 ',
                                            'Acidaminococcus sp. HPA0509 ', 'Acidovorax sp. JS42 ',
                                            'Acidovorax sp. NA3 ', 'Acidovorax sp. T1 ',
                                            'Acinetobacter ', 'Acinetobacter johnsonii ',
                                            'Acinetobacter towneri ',
                                            'Actinobaculum sp. oral taxon 183 str. F0552 ',
                                            'Actinomyces ', 'Actinomyces cardiffensis F0333 ',
                                            'Actinomyces dentalis DSM 19115 ',
                                            'Actinomyces georgiae ',
                                            'Actinomyces gerencseriae DSM 6844 ',
                                            'Actinomyces graevenitzii ',
                                            'Actinomyces graevenitzii C83 ',
                                            'Actinomyces graevenitzii F0530 ',
                                            'Actinomyces howellii ', 'Actinomyces johnsonii ',
                                            'Actinomyces massiliensis 4401292 ',
                                            'Actinomyces massiliensis F0489 ',
                                            'Actinomyces naeslundii ', 'Actinomyces odontolyticus ',
                                            '… 1949 more'],
                                'values': ['0', '0', '1', '0', '0', '0', '0', '0', '0', '0', '0',
                                           '0', '1', '0', '0', '0', '0', '0', '0', '1', '0', '0',
                                           '1', '1', '0', '0', '0', '1', '0', '0',
                                           '… 1949 more']}}}
```
