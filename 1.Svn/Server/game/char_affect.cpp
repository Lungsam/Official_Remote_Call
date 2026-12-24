//Find in void CHARACTER::ClearAffect(bool bSave)

			if ( IS_NO_CLEAR_ON_DEATH_AFFECT(pkAff->dwType) || IS_NO_SAVE_AFFECT(pkAff->dwType) )
			{
				++it;
				continue;
			}

///Add

#if defined(KD_REMOTE_CALL)
			if (pkAff->dwType == AFFECT_REMOTE_CALL_BUFF_SAFEBOX || pkAff->dwType == AFFECT_REMOTE_CALL_BUFF_GENERAL_SHOP)
			{
				++it;
				continue;
			}
#endif