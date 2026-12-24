// Find In int CInputMain::PlayerCommand(LPCHARACTER ch, const char* data, size_t uiBytes)
		case PLAYER_CMD_PVP:
			do_pvp(ch, szArg, 0, 0);
			break;

///Add

#if defined(KD_REMOTE_CALL)
		case PLAYER_CMD_REMOTE_CALL:
			ch->RemoteCall_Command(p->subCmd);
			break;
#endif