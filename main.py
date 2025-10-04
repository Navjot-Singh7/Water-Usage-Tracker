from kivymd.app import MDApp
from kivy.lang import Builder
import water_usage_database as db
from datetime import *
from kivymd.uix.dialog import MDDialog
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.list import TwoLineListItem
from kivy.core.window import Window

class HistoryContent(BoxLayout):
	pass

class myapp(MDApp):
	
	def check_usage(self):
		try:
			value = db.get_data()[-1][1]
		except IndexError:
			value = 0
		time = datetime.now()
		time = time.strftime("%Y-%m-%d / %I:%M %p")
		if self.root.ids.input.text != "":
			if self.root.ids.input.text != value:
				if value != 0:
					try:
						usage = f"{int(self.root.ids.input.text)-int(value)} L\n[size=20]has been used Since last check \n {db.get_data()[-1][0]}[/size]"
						self.root.ids.water_amount.text = usage
						db.add_value(time , self.root.ids.input.text)
						self.root.ids.input.text = ""
					except ValueError:
						self.root.ids.water_amount.text = "Invalid Input"
						self.root.ids.input.text = ""
				else:
					self.root.ids.water_amount.text = f"0 L\n[size=20]has been used Since last check\n{time}[/size]"
					db.add_value(time , self.root.ids.input.text)
					self.root.ids.input.text = ""
			
			else:
				self.root.ids.water_amount.text = f"0 L\n[size=20]has been used Since last check\n{db.get_data()[-1][0]}[/size]"
				self.root.ids.input.text = ""
		
	
	def show_history(self):
		content_widget = HistoryContent()
		self.dialog = MDDialog(
									title="Usage History",
									size_hint= (.7 , .5),
									type="custom",
									content_cls=content_widget,
									)
		
		datas = db.get_history()
		if datas == []:
			item = TwoLineListItem(text="No Data Found", secondary_text="Please add some data first")
			content_widget.ids.history.add_widget(item)
		for data in datas:
			item = TwoLineListItem(text=f"Meter Value {data[1]}", secondary_text=data[0])
			content_widget.ids.history.add_widget(item)
		
		self.dialog.open()
	
	def build(self):
		self.theme_cls.theme_style = "Dark"
		self.theme_cls.primary_palette = "Blue"
		Window.size = (400, 600)
		db.create_database()
		return Builder.load_string("""

<HistoryContent>:
	id: content
	orientation: "vertical"
	size_hint_y: None
	height: 600
	
	ScrollView:
		MDList:
			id: history

MDFloatLayout:
	
	MDCard:
		size_hint : .87, .1
		elevation: 5
		pos_hint: {"center_y": .94, "center_x": .5}
		orientation: "vertical"
	
		MDLabel:
			markup: True
			italic: True
			text: "[u]Water [b]Usage[/b] Tracker[/u]"
			halign: "center"
			font_size: "35sp"
			theme_text_color: "Custom"
			text_color: self.theme_cls.primary_color
	
	MDCard:
		size_hint: .8, .5
		pos_hint: {"center_x": .5, "center_y": .6}
		elevation: 5
		orientation: "vertical"
		padding: 30
		spacing: 50
		
					
		MDLabel:
			markup: True
			id: water_amount
			text: "_ _ _"
			halign: "center"
			bold: True
			font_size: "35sp"
			size_hint_y: None
			height:dp(35)
			#md_bg_color: "white"
			pos_hint: {"top":.8}
						
		MDTextField:
			id: input
			hint_text: "Meter Value"
			size_hint_x: .7
			icon_right: "gauge"
			pos_hint: {"center_x": .5}
						
		MDRoundFlatIconButton:
			text: "Check Usage"
			icon: "water-check-outline"
			pos_hint: {"center_x": .5}
			size_hint_x: .6
			on_release: app.check_usage()		
	
	MDRoundFlatButton:
		text: "SHOW HISTORY"
		pos_hint: {"center_x": .5 , "center_y": .25}
		theme_text_color: "Custom"
		text_color: self.theme_cls.primary_color
		on_release: app.show_history()

""")

myapp().run()