import csv
import matplotlib.pyplot as plt

def generate_population_dictionary(filename):
    """Generate population dictionary from CSV data

       Return a dictionary following the structure:
       "Africa":{population:[100,200,300], years: [1990,2000,2010]}
    """
    population_per_continent = {}

    with open(filename, 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        for line in reader:
            continent = (line['Entity'])
            year = int(line['Year'])
            population = int(float(line['num_internet_users']))

            if continent not in population_per_continent:
                population_per_continent[continent] = {'population' : [], 'years': []}

            population_per_continent[continent]['population'].append(population)
            population_per_continent[continent]['years'].append(year)

    return population_per_continent

def generate_plots_from_dictionary(population_dictionary):
    """Generate plots per continent from the dictionary
    One plot per continent
    """
    for continent in population_per_continent:
        years = population_per_continent[continent]['years']
        population = population_per_continent[continent]['population']
        plt.plot(years, population, label=continent, marker='o', alpha=0.5)
    
    plt.title("World Internet Population per continent")
    plt.xlabel("years")
    plt.ylabel("Internet users (in billion)")
    plt.grid(True)
    plt.legend()
    plt.show()

filename = 'internetusers.csv'

#display internet population
population_per_continent = generate_population_dictionary(filename)
generate_plots_from_dictionary(population_per_continent)
