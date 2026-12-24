#*-# If you dont Have Add

# Find in class Button(Window): (X2)  __init__ and __del__

		self.eventArgs = None

# Add
		self.showtooltipevent = None
		self.showtooltiparg = None
		self.hidetooltipevent = None
		self.hidetooltiparg = None

# Find 
	def ShowToolTip(self):
		if self.ToolTipText:
			self.ToolTipText.Show()

# Add
		if self.showtooltipevent:
			apply(self.showtooltipevent, self.showtooltiparg)

# Find
	def HideToolTip(self):
		if self.ToolTipText:
			self.ToolTipText.Hide()

# Add
		if self.hidetooltipevent:
			apply(self.hidetooltipevent, self.hidetooltiparg)

#Find
	def HideToolTip(self): 

# Add
	def SetShowToolTipEvent(self, func, *args):
		self.showtooltipevent = func
		self.showtooltiparg = args

	def SetHideToolTipEvent(self, func, *args):
		self.hidetooltipevent = func
		self.hidetooltiparg = args


