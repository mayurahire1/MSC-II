from mrjob.job import MRJob
from mrjob.step import MRStep

class MRMax(MRJob):
    def mapper(self, key, line):
        for word in line.split():
            word = word.lower()
            yield word,1

    def reducer(self, word, counts):
        total = sum(counts)

        yield None, (total, word)

    def reducer_max(self, key, values):
        yield max(values)

    def steps(self):
        return[
            MRStep(mapper=self.mapper,reducer=self.reducer),
            MRStep(reducer=self.reducer_max)
        ]

if __name__ == '__main__':
    MRMax.run()