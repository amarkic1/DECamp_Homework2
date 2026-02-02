1. 128.3 MiB - This is the uncompressed file size of yellow_tripdata_2020-12.csv

Code is in question_1.py

2. green_tripdata_2020-04.csv - Kestra renders `{{inputs.taxi}}_tripdata_{{inputs.year}}-{{inputs.month}}.csv`

3. 24,648,499 rows - Total rows for Yellow Taxi data for all CSV files in 2020.

Code is in question_3.py

4. 1,734,051 rows - Total rows for Green Taxi data for all CSV files in 2020.

Code is in question_4.py

5. 1,925,152 rows - Rows in Yellow Taxi data for March 2021.

Code is in question_5.py

6. Add a timezone property set to America/New_York in the Schedule trigger configuration. Kestra Schedule triggers use IANA timezone identifiers.

Example:
```yaml
triggers:
  - id: monthly_schedule
    type: io.kestra.plugin.core.trigger.Schedule
    cron: "0 0 1 * *"
    timezone: America/New_York
```

## Kestra Flow

Kestra flow for the pipeline is in flows/taxi_etl.yml

## Backfill Instructions for 2021 Data

To backfill data for 2021 (January to July) for both yellow and green taxi:

1. Use Kestra backfill functionality in scheduled flow
2. Select time period: 2021-01-01 to 2021-07-31
3. Run for both yellow and green taxi data (select correct service in taxi input)

Alternatively, run the flow manually for each month using the inputs:
- taxi: yellow/green
- year: 2021
- month: 01, 02, 03, 04, 05, 06, 07
