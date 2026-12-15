import xbmc
import xbmcgui

home = xbmcgui.Window(10000)
skin = home.getProperty("CurrentSkin")
if skin == "skin.estuary.modv2.mr2k":
    xbmc.executebuiltin("SetFocus(8000)")
else:
    pass 
