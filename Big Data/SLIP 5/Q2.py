# 2. Consider the Friends Data set. Write a Map Reduce program to find average number friends for each age value.


from mrjob.job import MRJob

class MRAverageFriends(MRJob):
    def mapper(self, key, line):
        (userID, name, age, friends) = line.split(",")

        yield age, int(friends)

    def reducer(self, age, friends):
        friends = list(friends)
        yield age, sum(friends) / len(friends)

if __name__ == '__main__':
    MRAverageFriends.run()