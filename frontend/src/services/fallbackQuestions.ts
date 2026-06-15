/**
 * Client-Side Fallback Question Bank
 * ====================================
 * Used when the backend is completely unreachable.
 * Contains 5 questions per difficulty per domain (240 total).
 */

import type { QuestionResponse } from '../types/question';

const FALLBACK: Record<string, Record<string, string[]>> = {
  Java: {
    Easy: [
      "What is the JVM, and what role does it play in Java execution?",
      "Explain the difference between JDK, JRE, and JVM.",
      "What are the main features of object-oriented programming in Java?",
      "What is the difference between == and .equals() in Java?",
      "What are primitive data types in Java? Name all eight.",
    ],
    Medium: [
      "Explain JVM memory management and the different memory areas.",
      "How does garbage collection work in Java?",
      "What is the difference between HashMap and ConcurrentHashMap?",
      "Explain the concept of Java Streams and provide a use case.",
      "What are checked vs unchecked exceptions?",
    ],
    Hard: [
      "Design a custom class loader that supports hot-reloading of classes.",
      "How would you diagnose and fix a memory leak in a production Java application?",
      "Explain the Java Memory Model and its implications for concurrent programming.",
      "How would you implement a lock-free data structure in Java?",
      "Explain how the Fork/Join framework works and when to use it.",
    ],
  },
  Python: {
    Easy: [
      "What are Python's main data types?",
      "Explain the difference between a list and a tuple in Python.",
      "What is a Python decorator?",
      "How does Python handle memory management?",
      "What are list comprehensions and why are they useful?",
    ],
    Medium: [
      "Explain Python's GIL and its impact on multi-threaded applications.",
      "How do generators work in Python, and when would you use them?",
      "Explain the difference between deepcopy and shallow copy.",
      "How does Python's garbage collector handle circular references?",
      "Explain the difference between @staticmethod and @classmethod.",
    ],
    Hard: [
      "Design a metaclass that enforces a singleton pattern across multiple inheritance.",
      "How would you optimize a Python application that processes millions of records?",
      "Explain Python's descriptor protocol and how it's used internally.",
      "How would you implement an async event loop from scratch?",
      "Design a plugin system using Python's importlib and metaclasses.",
    ],
  },
  JavaScript: {
    Easy: [
      "What is the difference between let, const, and var?",
      "Explain what closures are in JavaScript.",
      "What is the difference between == and === in JavaScript?",
      "What is hoisting in JavaScript?",
      "What is the difference between null and undefined?",
    ],
    Medium: [
      "Explain the JavaScript event loop and how it handles async operations.",
      "What is prototypal inheritance and how does it differ from classical inheritance?",
      "Explain the difference between Promise.all, Promise.race, and Promise.allSettled.",
      "How does the 'this' keyword work in different contexts?",
      "Explain debouncing and throttling with use cases.",
    ],
    Hard: [
      "Design a reactive state management system from scratch using Proxies.",
      "How would you implement a custom async iterator with backpressure support?",
      "Explain the internals of V8's hidden classes and inline caching.",
      "Implement a promise-based task scheduler with concurrency limits.",
      "Design a virtual DOM diffing algorithm and explain its time complexity.",
    ],
  },
  React: {
    Easy: [
      "What is the virtual DOM and why does React use it?",
      "Explain the difference between props and state in React.",
      "What are React hooks and why were they introduced?",
      "What is JSX and how does it differ from HTML?",
      "What is the difference between controlled and uncontrolled components?",
    ],
    Medium: [
      "Explain React's reconciliation algorithm and how it optimizes re-renders.",
      "When would you use useCallback vs useMemo?",
      "How does React's Context API work, and what are its performance implications?",
      "Explain the useEffect hook's cleanup mechanism.",
      "What are Higher-Order Components and how do they compare to hooks?",
    ],
    Hard: [
      "Design a performant virtualized list component that handles 100k+ items.",
      "Explain React's concurrent rendering mode and how Suspense works under the hood.",
      "How would you architect a micro-frontend system using React?",
      "Implement a custom React renderer for a non-DOM target.",
      "Design a state management solution that handles optimistic updates with rollback.",
    ],
  },
  "Node.js": {
    Easy: [
      "What is Node.js and how does it differ from browser JavaScript?",
      "Explain the concept of middleware in Express.js.",
      "What is npm and how does package management work?",
      "What is the difference between require() and import?",
      "How do you handle errors in Node.js callbacks?",
    ],
    Medium: [
      "Explain the Node.js event loop phases in detail.",
      "How do streams work in Node.js?",
      "What is the cluster module and how does it improve performance?",
      "Explain the difference between process.nextTick() and setImmediate().",
      "What is the Worker Threads module and when should you use it?",
    ],
    Hard: [
      "Design a rate-limited, distributed task queue using Node.js.",
      "How would you implement zero-downtime deployments?",
      "Design a real-time WebSocket server that handles 100k concurrent connections.",
      "How would you implement a custom stream transform for processing large CSV files?",
      "How would you build a serverless function runtime in Node.js?",
    ],
  },
  "Spring Boot": {
    Easy: [
      "What is dependency injection and how does Spring implement it?",
      "Explain the purpose of Spring Boot's auto-configuration.",
      "What are the main Spring Boot starter packages?",
      "What is the difference between @Controller and @RestController?",
      "Explain the concept of beans in Spring Framework.",
    ],
    Medium: [
      "How does Spring Security's filter chain work?",
      "How does Spring Boot handle transaction management?",
      "What are Spring Profiles and how do you use them?",
      "Explain how Spring Data JPA simplifies database operations.",
      "What is the difference between @Autowired constructor vs field injection?",
    ],
    Hard: [
      "Design a microservices architecture using Spring Cloud.",
      "How would you implement a custom Spring Boot auto-configuration module?",
      "Explain Spring's proxy-based AOP internals and its limitations.",
      "Design a multi-tenant Spring Boot application with database isolation.",
      "Explain how Spring WebFlux works and when to use it over Spring MVC.",
    ],
  },
  Database: {
    Easy: [
      "What is the difference between SQL and NoSQL databases?",
      "Explain what ACID properties mean in database systems.",
      "What is database indexing and why is it important?",
      "Explain the concept of database normalization.",
      "What are database transactions?",
    ],
    Medium: [
      "Explain database normalization and denormalization trade-offs.",
      "How does database sharding work?",
      "What is the CAP theorem and how does it apply to distributed databases?",
      "Explain the difference between optimistic and pessimistic locking.",
      "What is a materialized view and when would you use one?",
    ],
    Hard: [
      "Design a distributed database system that supports both strong and eventual consistency.",
      "How would you implement a write-ahead log for crash recovery?",
      "Explain how MVCC works and how different databases implement it.",
      "Design a database migration strategy for zero-downtime deployments.",
      "Explain consensus algorithms (Raft/Paxos) used in distributed databases.",
    ],
  },
  SQL: {
    Easy: [
      "What is the difference between INNER JOIN and LEFT JOIN?",
      "Explain the GROUP BY clause with an example.",
      "What are primary keys and foreign keys?",
      "What is the difference between WHERE and HAVING clauses?",
      "What are aggregate functions in SQL?",
    ],
    Medium: [
      "Explain SQL window functions with practical examples.",
      "How do you optimize a slow SQL query?",
      "What are CTEs (Common Table Expressions) and when would you use them?",
      "How do indexes work internally in a relational database?",
      "What is a correlated subquery?",
    ],
    Hard: [
      "Design an efficient query to find the Nth highest salary.",
      "Explain query execution plans and how the query optimizer makes decisions.",
      "How would you implement a recursive hierarchical query?",
      "Design a database schema for a social media feed.",
      "How would you handle deadlocks in SQL transactions?",
    ],
  },
  "Machine Learning": {
    Easy: [
      "What is the difference between supervised and unsupervised learning?",
      "Explain what overfitting is and how to prevent it.",
      "What is the bias-variance tradeoff?",
      "What is a confusion matrix?",
      "What is the purpose of train/test split?",
    ],
    Medium: [
      "Explain how gradient descent works and its variants.",
      "How do you handle imbalanced datasets?",
      "Explain cross-validation and when to use different strategies.",
      "What is regularization? Explain L1 vs L2.",
      "How do ensemble methods work?",
    ],
    Hard: [
      "Design an end-to-end ML pipeline for fraud detection at scale.",
      "Explain the mathematical foundation of SVMs and kernel trick.",
      "How would you implement a feature store for real-time ML inference?",
      "Design an A/B testing framework for ML model deployment.",
      "Design a recommendation system that handles cold-start problems.",
    ],
  },
  "Deep Learning": {
    Easy: [
      "What is a neural network and how does it learn?",
      "Explain the difference between CNN and RNN.",
      "What is the activation function and why is it necessary?",
      "What is backpropagation?",
      "What is dropout and why is it used?",
    ],
    Medium: [
      "Explain the transformer architecture and self-attention mechanism.",
      "What is transfer learning and when should you use it?",
      "Explain batch normalization and why it helps training.",
      "How do attention mechanisms work in seq-to-seq models?",
      "Explain the architecture of ResNet and skip connections.",
    ],
    Hard: [
      "Design a multi-modal deep learning architecture for image captioning.",
      "Explain the training dynamics of GANs.",
      "How would you implement distributed training across multiple GPUs?",
      "Explain how diffusion models work for image generation.",
      "Design a self-supervised learning pipeline for unlabeled data.",
    ],
  },
  DevOps: {
    Easy: [
      "What is CI/CD and why is it important?",
      "Explain the difference between Docker containers and virtual machines.",
      "What is version control and why do teams use Git?",
      "What is a Dockerfile and what are its main instructions?",
      "What is the difference between a Docker image and a container?",
    ],
    Medium: [
      "Explain Kubernetes pod lifecycle and common deployment strategies.",
      "How do you implement infrastructure as code using Terraform?",
      "Explain blue-green vs canary deployment strategies.",
      "How does Docker networking work?",
      "How would you set up monitoring for a microservices system?",
    ],
    Hard: [
      "Design a complete CI/CD pipeline with canary deployments.",
      "How would you implement a disaster recovery strategy?",
      "Explain how to design an observability stack for distributed systems.",
      "Design a GitOps workflow for managing Kubernetes clusters.",
      "How would you implement chaos engineering in production?",
    ],
  },
  "System Design": {
    Easy: [
      "What is horizontal scaling vs vertical scaling?",
      "Explain what a load balancer does.",
      "What is caching and how does it improve performance?",
      "What is a CDN and how does it work?",
      "What is the difference between monolithic and microservices?",
    ],
    Medium: [
      "Design a URL shortening service like bit.ly.",
      "Explain event-driven architecture and when to use it.",
      "How would you design a notification system?",
      "Design a rate limiter for a distributed environment.",
      "How would you design an API gateway?",
    ],
    Hard: [
      "Design a real-time chat system for millions of concurrent users.",
      "Design a distributed search engine like Elasticsearch.",
      "Design a global CDN with sub-100ms latency.",
      "Design a real-time collaborative editing system like Google Docs.",
      "Design a video streaming platform with adaptive bitrate.",
    ],
  },
  "Operating Systems": {
    Easy: [
      "What is the difference between a process and a thread?",
      "Explain what virtual memory is.",
      "What are the main CPU scheduling algorithms?",
      "What is a system call?",
      "What is a context switch?",
    ],
    Medium: [
      "Explain deadlock conditions and prevention.",
      "How does paging work in virtual memory?",
      "What is the difference between user space and kernel space?",
      "Explain the producer-consumer problem.",
      "How do semaphores and mutexes differ?",
    ],
    Hard: [
      "Design a custom memory allocator.",
      "Explain how the Linux kernel handles context switching.",
      "Design a file system that supports snapshots.",
      "Design a container runtime using Linux namespaces and cgroups.",
      "Explain copy-on-write and its OS applications.",
    ],
  },
  "Computer Networks": {
    Easy: [
      "Explain the OSI model and its seven layers.",
      "What is the difference between TCP and UDP?",
      "How does DNS resolution work?",
      "What is an IP address?",
      "What is HTTP and how does it work?",
    ],
    Medium: [
      "Explain the TCP three-way handshake.",
      "How does HTTPS work and what role does TLS play?",
      "Explain the difference between symmetric and asymmetric encryption.",
      "How does NAT work?",
      "Explain subnetting with an example.",
    ],
    Hard: [
      "Design a custom application-layer protocol for real-time gaming.",
      "Explain TCP congestion control algorithms.",
      "Design a secure VPN protocol.",
      "How does QUIC improve upon TCP?",
      "Design a DDoS mitigation system.",
    ],
  },
  "Data Structures": {
    Easy: [
      "What is the difference between an array and a linked list?",
      "Explain how a stack and queue work.",
      "What is a hash table and how does it handle collisions?",
      "What is a binary tree?",
      "What is a priority queue?",
    ],
    Medium: [
      "Explain self-balancing BSTs and their rotation operations.",
      "How does a trie work?",
      "Explain BFS and DFS with use cases.",
      "What is a heap and how does heapify work?",
      "What is a bloom filter?",
    ],
    Hard: [
      "Design a persistent data structure with efficient versioning.",
      "Implement a lock-free concurrent hash map.",
      "Explain B+ trees in database indexing.",
      "Design a data structure with O(1) insert, delete, and getRandom.",
      "How would you implement an LRU cache with O(1) operations?",
    ],
  },
  Algorithms: {
    Easy: [
      "Explain the difference between linear search and binary search.",
      "What is Big O notation?",
      "Explain how bubble sort works.",
      "What is recursion? Give an example.",
      "How does merge sort work?",
    ],
    Medium: [
      "Explain dynamic programming and the knapsack problem.",
      "How does Dijkstra's algorithm work?",
      "Explain amortized analysis with an example.",
      "Explain topological sorting and its applications.",
      "Explain memoization vs tabulation in DP.",
    ],
    Hard: [
      "Design an algorithm for shortest path with negative edge weights.",
      "Explain the A* algorithm and its heuristic.",
      "How would you approximately solve the traveling salesman problem?",
      "Explain the Ford-Fulkerson algorithm for maximum flow.",
      "Design an efficient algorithm for the N-Queens problem.",
    ],
  },
};

let usedQuestions: Set<string> = new Set();

/**
 * Get a client-side fallback question when the backend is unreachable.
 */
export function getClientFallbackQuestion(domain: string, difficulty: string): QuestionResponse {
  const domainQuestions = FALLBACK[domain];
  if (!domainQuestions) {
    return {
      success: true,
      question: `Explain a key concept in ${domain} that a ${difficulty.toLowerCase()}-level candidate should know.`,
      domain,
      difficulty,
      source: 'fallback',
      generated_at: new Date().toISOString(),
    };
  }

  const questions = domainQuestions[difficulty] || domainQuestions['Medium'] || [];
  
  // Try to pick a question not yet used in this session
  const unused = questions.filter(q => !usedQuestions.has(q));
  const pool = unused.length > 0 ? unused : questions;
  const question = pool[Math.floor(Math.random() * pool.length)];
  
  usedQuestions.add(question);

  return {
    success: true,
    question,
    domain,
    difficulty,
    source: 'fallback',
    generated_at: new Date().toISOString(),
  };
}

/** Reset the used questions tracker (e.g., on session reset) */
export function resetUsedQuestions() {
  usedQuestions = new Set();
}
