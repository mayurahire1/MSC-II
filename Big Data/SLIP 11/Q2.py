# 2. Consider the Customer order Data set. Write a Map Reduce program to find the amount spent by each customer.


from mrjob.job import MRJob

class MRCustomerOrders(MRJob):
    def mapper(self, key, line):
        (customerId, productId, amount) = line.split(",")

        yield customerId, float(amount)

    def reducer(self, customerId, amounts):
        total = sum(amounts)

        yield customerId, total
if __name__ == '__main__':
    MRCustomerOrders.run()