import datetime


CLASS_DAYS = ['Monday', 'Wednesday', 'Thursday']
DISPLAY_DAYS = CLASS_DAYS

# Fall
'''
SPECIAL_DATES = [
    (datetime.datetime(2026, 9, 7), 'Labor Day: no classes.'),    
    (datetime.datetime(2026, 10, 12), 'Indigenous Peoples\' Day: no classes.'),
    (datetime.datetime(2026, 10, 13), 'Fall Break: no classes.'),
    (datetime.datetime(2026, 10, 27), 'Tanner Conference: no classes.'),
    (datetime.datetime(2026, 11, 25), 'Thanksgiving Break: no classes.'),    
    (datetime.datetime(2026, 11, 26), 'Thanksgiving Break: no classes.'),    
    (datetime.datetime(2026, 11, 27), 'Thanksgiving Break: no classes.'),    
    (datetime.datetime(2026, 12, 10), 'Reading Period Begins.'),    
    (datetime.datetime(2026, 12, 14), 'Final Exam Period Begins.'),    
]

READING_PERIOD_START = datetime.datetime(2026, 12, 10)
'''

# Spring
# Spring 2027 (Classes: Jan 25 - May 5)
SPECIAL_DATES = [
    (datetime.datetime(2027, 2, 15), 'Presidents\' Day: no classes. Monday schedule on Tuesday.'),
    (datetime.datetime(2027, 3, 22), 'Spring Break: no classes.'),
    (datetime.datetime(2027, 3, 23), 'Spring Break: no classes.'),
    (datetime.datetime(2027, 3, 24), 'Spring Break: no classes.'),
    (datetime.datetime(2027, 3, 25), 'Spring Break: no classes.'),
    (datetime.datetime(2027, 3, 26), 'Spring Break: no classes.'),
    (datetime.datetime(2027, 4, 14), 'Ruhlman Conference: no classes.'),
    (datetime.datetime(2027, 4, 19), 'Patriots\' Day: no classes.'),
    (datetime.datetime(2027, 5, 6), 'Reading Period Begins.'),
    (datetime.datetime(2027, 5, 10), 'Final Exam Period Begins.'),
]

READING_PERIOD_START = datetime.datetime(2027, 5, 6)


def is_date_special(current):
    for d, desc in SPECIAL_DATES:
        if d == current:
            return desc

    return None


def generate_yml_calendar():
    course_start = datetime.datetime(2027, 1, 25)
    course_end = datetime.datetime(2027, 5, 13)

    start = course_start - datetime.timedelta(days=course_start.weekday())
    end = course_end + datetime.timedelta(days=6 - course_end.weekday())

    print('events:')

    current = start
    while current <= end:
        day = current.strftime('%A')

        if day in DISPLAY_DAYS:        
            print('  - month: "{}"'.format(current.strftime('%B')))
            print('    day: "{}"'.format(current.strftime('%d')))
            print('    day-of-week: "{}"'.format(day))

            desc = is_date_special(current)
            if desc is not None:
                print('    special: "{}"'.format(desc))

            if day in CLASS_DAYS:
                print('    topic:')

            print('    due:')
            print('    released:')
            print('    pre-class:')

            if current >= READING_PERIOD_START:
                print('    class-meetings-over: true')
                
            print('')

        current = current + datetime.timedelta(days=1)



def main():    
    generate_yml_calendar()

    
if __name__ == '__main__':
    main()
