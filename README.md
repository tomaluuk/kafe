# Kafe - a Kafka powered cafe

## Introduction
This is a personal learning project simulating a cafe using **Kafka**, **Python**, and **Kubernetes**. 
The code in this project is written by hand, the old-school way, 
because that's how I learn the best. Use of AI is limited to exploratory 
purposes: to help me deepen my understanding of how Kafka and Kubernetes 
work in detail, 
and to aid me with debugging and learning from those issues.

### The architecture
The components of the cafe are asynchronous. They are:
- Customer
    - Produces an order
    - Listens ready orders
- Barista
    - Listens for Orders
    - Prepares the Coffee in the Order according to instructions
    - Updates the Order's state during processing
    - Set's ready Orders ready for pickup
- Order
    - Created by a Customer
    - Passed to into a queue for Baristas to Consume
    - Holds the state of the Coffee
- Coffee
    - Abstract Base Class (ABC) for valid types of coffee
    - Contains the set of instructions for Baristas to prepare the coffee

Later I want to implement Kubernetes as part of this project 
where each K8S cluster represents a team of Baristas. A working group of 
Baristas might catch a norovirus, failing the cluster, and requiring 
another team of Baristas (a fallback cluster) to take over the cafes Orders. 