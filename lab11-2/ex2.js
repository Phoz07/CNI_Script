const handleFetchData = async () => {
    try {
        const response = await fetch("http://10.30.7.250:5001/api/v1/device");
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();
        return data;
    } catch (error) {
        console.error("Error fetching data:", error);
        return null;
    }
};

const main = async () => {
    const rawData = await handleFetchData();

    if (!rawData || !rawData.devices) {
        console.log("No data found or API error.");
        return;
    }

    const targetDevices = ["R1-4.itkmitl.lab", "R2-4", "R3-4.itkmitl.lab"];

    const ourRouter = rawData.devices.filter((device) =>
        targetDevices.includes(device.name),
    );

    if (ourRouter.length === 0) {
        console.log("No matching devices found.");
        return;
    }

    ourRouter.forEach((router) => {
        console.log(`Router: ${router.name}`);
        console.log(
            "==================================================================================",
        );

        router.interfaces?.forEach((iface) => {
            const updateDate = iface.bw_usage_update
                ? new Date(iface.bw_usage_update * 1000).toLocaleString()
                : "N/A";

            console.log(`Interface: ${iface.description || "No Description"}`);
            console.log(
                `   IP Address:       ${iface.ipv4_address} / ${iface.subnet}`,
            );
            console.log(
                `   Status:           Admin: ${iface.admin_status}, Oper: ${iface.operational_status}`,
            );

            console.log(`   [Inbound Traffic]`);
            console.log(`      Usage Octets:  ${iface.bw_in_usage_octets}`);
            console.log(
                `      Usage Per Sec: ${iface.bw_in_usage_persec?.toFixed(2)} bps`,
            );
            console.log(
                `      Usage Percent: ${iface.bw_in_usage_percent?.toFixed(2)} %`,
            );

            console.log(`   [Outbound Traffic]`);
            console.log(`      Usage Octets:  ${iface.bw_out_usage_octets}`);
            console.log(
                `      Usage Per Sec: ${iface.bw_out_usage_persec?.toFixed(2)} bps`,
            );
            console.log(
                `      Usage Percent: ${iface.bw_out_usage_percent?.toFixed(2)} %`,
            );

            console.log(`   [Meta Info]`);
            console.log(
                `      Last Update:   ${updateDate} (Timestamp: ${iface.bw_usage_update})`,
            );
            console.log(
                `      IP Range Int:  Start: ${iface.start_ip}, End: ${iface.end_ip}`,
            );

            console.log(
                "----------------------------------------------------------------------------------",
            );
        });
        console.log("\n");
    });
};

main();