from funcs import *

NEIGHBOR_NODES = ((-1, -1), (-1, 1), (-1, 0), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1),)

class Graph():
  def __init__(self, tiles, ):
    self.nodes = tiles
    # node is a key, leads to a collection of edge objects
    self.edges = self.createEdges()

  def reset(self,):
    for node in self.nodes:
      node.prev = None

  def createEdges(self, ):
    edges = {}

    # we want to go through all the nodes, and create a base graph of edges.
    # dont really worry about time complexity since this function will only really run once
    for loc1 in self.nodes:
      for offset in NEIGHBOR_NODES:
        loc2 = (loc1[0] + offset[0], loc1[1] + offset[1])
        if loc2 in self.nodes:
          e = Edge(self.nodes[loc1], self.nodes[loc2])
          edges[self.nodes[loc1]] = e
      
    return edges

  def openNode(self, node):
    for edge in self.edges[node]:
      for connection in edge:
        if node == connection:
          continue

        if not edge.connections[connection].solid:
          edge.traversable = True          

  def closeNode(self, node):
    for edge in self.edges[node]:
      edge.traversable = False

  # may need hyper optimizing because of the nature of pathfinding algorithms
  def calculateHeuristics(self, endNode):
    heuristics = {}
    for pos in self.nodes:
      h = getDistance(pos, endNode.pos)
      heuristics[self.nodes[pos]] = h
    for edge in self.edges:
      edge.heuristic(heuristics) 
    return heuristics

  def GBFS(self, startNode, endNode):
    path = []

    visitedNodes = []
    priorityQueue = []

    heuristics = self.calculateHeuristics(endNode)
    nodeCosts = heuristics.copy()
    curNode = startNode

    while True:
      if curNode == endNode:
        # backtrack
        while curNode.prevNode != None:
          movement = [0,0]
          otherNode = curNode.prevNode          
          # compare x values first
          if curNode.pos[0] < otherNode.pos[0]:
            movement[0] = -1
          elif curNode.pos[0] > otherNode.pos[0]:
            movement[0] = 1
          if curNode.pos[1] < otherNode.pos[1]:
            movement[1] = -1
          elif curNode.pos[1] < otherNode.pos[1]:
            movement[1] = 1

          path.append(movement)

          curNode = otherNode

        break


      elif curNode not in visitedNodes:
        visitedNodes.append(curNode)
        # add logic here
        for edge in self.edges[curNode]:
          if not edge.traversable:
            continue
          
          edgeConnectionIdx = 0
          for otherNode in edge.connections:
            if otherNode != curNode:
              neighborNode = otherNode
              break
            edgeConnectionIdx += 1

          if neighborNode in visitedNodes or neighborNode.solid:
            continue
          # sort costs out
          if nodeCosts[neighborNode] != nodeCosts[curNode] + edge.val[edgeConnectionIdx]:
            nodeCosts[neighborNode] = heuristics[nodeCosts] + edge.val[edgeConnectionIdx]
          neighborNode.prevNode = curNode

          # now add neighbor node to priority queue
          priorityQueueIndex = 0
          for node in priorityQueue:
            if nodeCosts[neighborNode] < nodeCosts[node]:
              priorityQueue.insert(priorityQueueIndex, neighborNode)
              break
            priorityQueueIndex += 1
          
          if priorityQueueIndex == len(priorityQueue):
            priorityQueue.append(neighborNode)
          
        # filter out uneeded nodes
        if len(priorityQueue > 0):
          temp = priorityQueue.pop(0)
          while temp in visitedNodes and len(priorityQueue > 0):
            temp = priorityQueue.pop(0)

          curNode = priorityQueue.pop(0)

class Edge():
  def __init__(self, connectionA, connectionB):
    self.connections = (connectionA, connectionB)
    self.traversable = True
    self.val = None

  def heuristic(self, heuristics):
    if heuristics[self.connections[0]] < heuristics[self.connections[1]]:
      self.val = (-1, 1)
    elif heuristics[self.connections[0]] > heuristics[self.connections[1]]:
      self.val = (1, -1)
    elif heuristics[self.connections[0]] == heuristics[self.connections[1]]:
      self.val = (0, 0)



