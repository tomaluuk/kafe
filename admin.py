from confluent_kafka import KafkaException
from confluent_kafka.admin import AdminClient, NewTopic

def create_topics() -> None:
    topics = ['customer_order', 'completed_order']
    admin_conf = {'bootstrap.servers': 'localhost:9092'}

    print(f"Creating topics: {topics}")
    with AdminClient(admin_conf) as admin:
        print("Fetching existing topics...")
        existing_topics = admin.list_topics(timeout=5).topics

        if existing_topics:
            print(f"Found existing topics: {list(existing_topics)}")
        
        topic_objects = [
            NewTopic(topic, num_partitions=1, replication_factor=1) 
            for topic 
            in topics
            if existing_topics.get(topic) is None
        ] 

        if not topic_objects:
            print("All topics already exist. No new topics to create.")
            return
        
        futures = admin.create_topics(topic_objects)

        for topic_name, future in futures.items():
            try:
                future.result()  # The result itself is None
                print(f"Topic '{topic_name}' created successfully")
            except KafkaException as e:
                print(f"Operation failed locally or on broker. Failed to create topic '{topic_name}': {e}")
            except TypeError as e:
                print(f"Failed to create topic '{topic_name}'. Invalid input type: {e}")
            except ValueError as e:
                print(f"Failed to create topic '{topic_name}'. Invalid input value: {e}")