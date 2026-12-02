# Consider the Movie Data set. Write a Map Reduce program to find average rating per Movie.

from mrjob.job import MRJob

class MRAverageMovieRating(MRJob):
    def mapper(self, key, line):
        (userID, movieID, rating, timestamp) = line.split("\t")
        yield movieID, float(rating)

    def reducer(self, movieID, ratings):
        ratings = list(ratings)
        average = sum(ratings)/len(ratings)
        yield movieID, average

if __name__ == '__main__':
    MRAverageMovieRating.run()