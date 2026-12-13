class Solution:
	def __init__(self, n, blacklist):
		self.whiteSize = n - len(blacklist)
		self.hmap = {ele: 1 for ele in blacklist}
		
		idx = n - 1
		for ele in self.hmap:
			if ele >= self.whiteSize:
				continue
			
			while idx in self.hmap:
				idx -= 1
			self.hmap[ele] = idx
			idx -= 1
			
	def pick(self):
		index = randint(0, self.whiteSize - 1)
		if index in self.hmap:
			return self.hmap[index]
		return index