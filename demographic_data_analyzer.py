import pandas as pd

def calculate_demographic_data(print_data=True):

    # Read data from file
    df = pd.read_csv("C:\\Users\\gokul\\Downloads\\adult.csv")

    # 1. How many people of each race
    race_count = df['race'].value_counts()

    # 2. Average age of men
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. Percentage of people with Bachelor's degree
    total_people = df.shape[0]
    bachelors = df[df['education'] == 'Bachelors']
    percentage_bachelors = round((len(bachelors) / total_people) * 100, 1)

    # 4. Percentage with advanced education earning >50K
    advanced_edu = df[
        (df['education'] == 'Bachelors') |
        (df['education'] == 'Masters') |
        (df['education'] == 'Doctorate')
    ]

    higher_education_rich = round(
        (len(advanced_edu[advanced_edu['salary'] == '>50K']) /
         len(advanced_edu)) * 100, 1)

    # 5. Percentage without advanced education earning >50K
    non_advanced_edu = df[
        (df['education'] != 'Bachelors') &
        (df['education'] != 'Masters') &
        (df['education'] != 'Doctorate')
    ]

    lower_education_rich = round(
        (len(non_advanced_edu[non_advanced_edu['salary'] == '>50K']) /
         len(non_advanced_edu)) * 100, 1)

    # 6. Minimum hours worked per week
    min_work_hours = df['hours-per-week'].min()

    # 7. Percentage of rich among those who work minimum hours
    min_workers = df[df['hours-per-week'] == min_work_hours]

    rich_percentage = round(
        (len(min_workers[min_workers['salary'] == '>50K']) /
         len(min_workers)) * 100, 1)

    # 8. Country with highest percentage earning >50K
    countries = df['native-country'].unique()

    highest_country = None
    highest_percentage = 0

    for country in countries:
        country_df = df[df['native-country'] == country]
        percentage = (
            len(country_df[country_df['salary'] == '>50K']) /
            len(country_df)
        ) * 100

        if percentage > highest_percentage:
            highest_percentage = percentage
            highest_country = country

    highest_earning_country = highest_country
    highest_earning_country_percentage = round(highest_percentage, 1)

    # 9. Most popular occupation in India earning >50K
    india_rich = df[
        (df['native-country'] == 'India') &
        (df['salary'] == '>50K')
    ]

    # Safety check (prevents error if no data)
    if not india_rich.empty:
        top_IN_occupation = india_rich['occupation'].value_counts().idxmax()
    else:
        top_IN_occupation = None

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:", percentage_bachelors)
        print("Higher education rich:", higher_education_rich)
        print("Lower education rich:", lower_education_rich)
        print("Min work hours:", min_work_hours)
        print("Rich percentage:", rich_percentage)
        print("Highest earning country:", highest_earning_country)
        print("Highest earning country percentage:",
              highest_earning_country_percentage)
        print("Top occupation in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
            highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }


# VERY IMPORTANT — this line runs the function
calculate_demographic_data()
