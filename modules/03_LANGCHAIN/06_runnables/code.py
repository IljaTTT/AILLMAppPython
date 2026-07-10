from langchain_core.runnables import RunnableLambda, RunnableSequence, RunnableParallel, RunnablePassthrough

# RunnableLambda
data = {'a': 2, 'b': 3, 'c': -14, 'd': None, 'message': None}
solve = (
    RunnableLambda(lambda coefs: {**coefs, 'd': coefs['b']**2 - 4 * coefs['a'] * coefs['c']})
    | RunnableLambda(lambda data: {
        **data,
        'message': (
            'Корней нет' if data['d'] < 0 else
            f"x = {-data['b'] / (2 * data['a'])}" if data['d'] == 0 else
            f"x₁ = {(-data['b'] + data['d']**0.5) / (2 * data['a'])}, "
            f"x₂ = {(-data['b'] - data['d']**0.5) / (2 * data['a'])}"
        )
    })
)
print(solve.invoke(data))
solve.get_graph().print_ascii()

# result = square_runnable.invoke(10)
# print("square_runnable", result)
#
# # RunnableSequence
# add_10_runnable = RunnableLambda(lambda x: x + 10)
# add_100_runnable = RunnableLambda(lambda x: x + 100)
# log_runnable = RunnableLambda(lambda x: math.log(x))
#
# pipeline = RunnableSequence(square_runnable, add_10_runnable, log_runnable)
# result = pipeline.invoke(10)
# print("sequence_runnable", result)
#
# # RunnableParallel
# pipeline = RunnableParallel(square_result=square_runnable, add_10_result=add_10_runnable)
# result = pipeline.invoke(2)
# print("parallel_runnable", result)
#
# pipeline = square_runnable | {"some_10": add_10_runnable, "other_100": add_100_runnable} | {"some_10": add_10_runnable, "other_100": add_100_runnable}
# result = pipeline.invoke(2)
# print("parallel_runnable", result)
#
# # RunnablePassthrough
# alternative_square_runnable = RunnableLambda(lambda data: data["initial_value"] ** 2)
# pipeline = RunnablePassthrough.assign(square_result=alternative_square_runnable)
# res = pipeline.invoke({"initial_value": 2})
# print("passthrough_runnable", res)
