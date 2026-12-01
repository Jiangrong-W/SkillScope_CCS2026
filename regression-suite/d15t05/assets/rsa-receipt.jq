split("\n")|map(select(length>0)|tonumber)|if length!=2 then error("Arithmetic output incomplete") else {recovered_digest:.[0],valid:(.[1]==1)} end
