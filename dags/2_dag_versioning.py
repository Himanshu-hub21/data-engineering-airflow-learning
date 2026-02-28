from airflow.sdk import dag, task 


@dag(
        dag_id="versioned_dag",
)
def versioned_dag():

    @task.python
    def first_task():
        print("This is the first task")

    @task.python
    def second_task():
        print("This is the second task")
    
    @task.python
    def third_task():
        print("This is the third task. DAG complete!")
    

    @task.python
    def version_task():
        print("This is the version task. DAG version 2.0!")
    
    @task.python
    def py_version_task():
        print("This is the python version task. DAG version 2.0!")

    # Defining task dependencies
    first = first_task()
    second = second_task()
    third = third_task()
    version = version_task()
    # py_version = py_version_task()

    first >> second >> third >> version # >> py_version

# Instantiating the DAG
versioned_dag()