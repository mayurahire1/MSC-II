# Consider the Friends Data set. Write a Map Reduce program to find number of friends per user.

from mrjob.job import MRJob

class MRFriendsCounter(MRJob):
    def mapper(self, key, line):
        (userID, name, age, friends) = line.split(",")

        yield userID, int(friends)

    def reducer(self, userID, friends):
        total = sum(friends)

        yield userID, total

if __name__ == '__main__':
    MRFriendsCounter.run()