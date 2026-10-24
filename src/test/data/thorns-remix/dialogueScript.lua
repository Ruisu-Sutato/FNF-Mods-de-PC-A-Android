playVideo = true;
playDialogue = true;

function onStartCountdown()
	if isStoryMode and not seenCutscene then
		if playVideo then
			startVideo('SenpaiFreakingDies');
			playVideo = false;
			return Function_Stop;
		elseif playDialogue then
			startDialogue('dialogue', 'LunchboxScary');
			playDialogue = false;
			return Function_Stop;
		end
	end
	return Function_Continue;
end